# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Check the skill's worked example against itself, and that its § citations resolve.

Usage: uv run check_examples.py SKILL_DIR
Exits 0 when clean, 1 on violations, printing `file:line: invariant: detail`,
and 2 on a usage error.
"""

import json
import re
import sys
from collections import Counter
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

# Same directory, so this resolves both as a script and under pytest.
from check_fences import _EXTERNAL, _strip

# Known gaps in the example. An entry that no longer applies is itself a violation.
LEAF_WITHOUT_ENTRY: set[str] = set()
INVOKED_WITHOUT_LEAF: set[str] = set()

_REQUIRED_KEYS = ("commands", "global_flags", "symbolic_error_codes", "exit_codes")
_SECTION_LEVEL = 2
_PROFILES = ("canonical_machine_profile", "isolation_profile")
_FINGERPRINT_FIELDS = ("schema_version", "fingerprint", "fingerprint_scope")

# Unlike check_fences, accept any info string, so `json title=x` still opens a fence.
_FENCE = re.compile(r"^(`{3,}|~{3,})\s*([^`]*?)\s*$")
_HEADING = re.compile(r"^(#{1,6})\s+(.+?)(?:\s+#+)?\s*$")
_LIST_ITEM = re.compile(r"^(?:[-*+]|\d+\.)\s")
_NUMBER = re.compile(r"^\d+\.\s+")
# Command words stop at a flag, a placeholder, or anything else that is not a
# plain lowercase word, such as `wgt_123` or `ids.txt`.
_INVOCATION = re.compile(
    r"(?<![\w-])widgetctl((?: +[a-z]+(?:-[a-z]+)*(?![A-Za-z0-9_-])(?![./:=@][^\s`]))*)"
)
_SENTENCE_END = re.compile(r"(?<!e\.g)(?<!i\.e)[.!?][)\"'*_]*\s+")
# A link, or `§` with an optional section number or range: `§0-1`, `§1-§5`; an en dash works too.
_LINK_OR_CITATION = re.compile(
    r"\[[^\]]*\]\((?P<target>[^)\s]+)\)|§(?:(?P<first>\d+)(?:\s*[-\u2013]\s*§?(?P<last>\d+))?)?"
)
_WORKFLOW_STEP = re.compile(r"Workflow §\d+(?:\s*[-\u2013]\s*§?\d+)?")


@dataclass(frozen=True)
class Fence:
    info: str
    line: int
    body: list[str]

    @property
    def lang(self) -> str:
        """The first word of the info string."""
        return self.info.partition(" ")[0].lower()


@dataclass
class Doc:
    path: Path
    headings: list[tuple[int, int, str]] = field(default_factory=list)  # (line, level, text)
    prose: list[tuple[int, str]] = field(default_factory=list)
    fences: list[Fence] = field(default_factory=list)


@dataclass(frozen=True)
class Citation:
    path: Path
    line: int
    token: str
    resolved: Path | None
    problem: str


def _parse(path: Path) -> Doc:
    doc = Doc(path)
    opening: tuple[str, Fence] | None = None
    for number, raw in enumerate(path.read_text().splitlines(), start=1):
        line = _strip(raw)
        match = _FENCE.match(line)
        if opening is not None:
            ticks, fence = opening
            if match and not match[2] and match[1].startswith(ticks):
                opening = None
            else:
                fence.body.append(line)
        elif match:
            fence = Fence(match[2], number, [])
            doc.fences.append(fence)
            opening = (match[1], fence)
        else:
            doc.prose.append((number, line))
            if heading := _HEADING.match(line):
                doc.headings.append((number, len(heading[1]), heading[2]))
    return doc


def _section(doc: Doc, line: int) -> Doc:
    """The part of `doc` from the level-2 heading at `line` to the next one."""
    end = next(
        (n for n, level, _ in doc.headings if n > line and level <= _SECTION_LEVEL), sys.maxsize
    )
    return Doc(
        doc.path,
        [heading for heading in doc.headings if line <= heading[0] < end],
        [prose for prose in doc.prose if line <= prose[0] < end],
        [fence for fence in doc.fences if line <= fence.line < end],
    )


def _payloads(section: Doc) -> Iterator[tuple[int, Any]]:
    """Each JSON value in the section, with its line; ndjson yields one per line."""
    for fence in section.fences:
        if fence.lang == "json":
            yield fence.line, json.loads("\n".join(fence.body))
        elif fence.lang == "ndjson":
            for offset, text in enumerate(fence.body, start=1):
                if text.strip():
                    yield fence.line + offset, json.loads(text)


def _nested_errors(value: Any) -> Iterator[Any]:
    if isinstance(value, dict):
        for key, child in value.items():
            if key == "error":
                yield child
            else:
                yield from _nested_errors(child)
    elif isinstance(value, list):
        for child in value:
            yield from _nested_errors(child)


def _find_sections(doc: Doc) -> tuple[dict[int, Doc], list[str]]:
    """Sections 1 to 4 by number, and a problem for each that is absent or repeated."""
    sections: dict[int, Doc] = {}
    problems: list[str] = []
    for number in range(1, 5):
        lines = [
            line
            for line, level, text in doc.headings
            if level == _SECTION_LEVEL and text.startswith(f"{number}. ")
        ]
        if len(lines) == 1:
            sections[number] = _section(doc, lines[0])
        else:
            line = lines[-1] if lines else 1
            detail = f"§{number} has {len(lines)} headings, expected 1"
            problems.append(f"{doc.path}:{line}: precondition: {detail}")
    return sections, problems


def _holds_payload(fence: Fence) -> bool:
    """Whether the whole body parses as one JSON object or array."""
    try:
        return isinstance(json.loads("\n".join(fence.body)), (dict, list))
    except ValueError:
        return False


def _check_fences(sections: dict[int, Doc]) -> list[str]:
    """§1 and §2 hold one json fence each, §4 holds only json, and every payload parses.

    §3 may hold other fences, but not a JSON object or array under another tag.
    A json or ndjson fence carries nothing after its language, or check_fences skips it.
    """
    problems = [
        f"{sections[4].path}:{fence.line}: precondition: "
        f"§4 fence is tagged {fence.info!r}, expected 'json'"
        for fence in sections[4].fences
        if fence.info != "json"
    ]
    problems += [
        f"{sections[3].path}:{fence.line}: precondition: "
        f"§3 fence holds JSON but is tagged {fence.info!r}, expected 'json' or 'ndjson'"
        for fence in sections[3].fences
        if fence.lang not in ("json", "ndjson") and _holds_payload(fence)
    ]
    problems += [
        f"{sections[number].path}:{fence.line}: precondition: "
        f"§{number} fence is tagged {fence.info!r}, expected {fence.lang!r}"
        for number in (1, 2, 3)
        for fence in sections[number].fences
        if fence.lang in ("json", "ndjson") and fence.info != fence.lang
    ]
    for number, section in sections.items():
        where = f"{section.path}:{section.headings[0][0]}: precondition: §{number}"
        count = sum(fence.lang == "json" for fence in section.fences)
        if number in (1, 2) and count != 1:
            problems.append(f"{where} has {count} json fences, expected 1")
        try:
            list(_payloads(section))
        except ValueError as exc:
            problems.append(f"{where} has a fence that does not parse: {exc}")
    return problems


def _type_problem(key: str, value: Any) -> str | None:
    """How the schema's `key` differs from the type the invariants read, if it does."""
    if key == "exit_codes":
        return None if isinstance(value, dict) else "is not an object"
    if not isinstance(value, list):
        return "is not a list"
    if key != "symbolic_error_codes" and not all(isinstance(item, dict) for item in value):
        return "is not a list of objects"
    return None


def _check_contents(sections: dict[int, Doc]) -> list[str]:
    """The schema keys and error payloads that the invariants read are there."""
    found: list[tuple[int, str]] = []
    for number in (1, 2):
        line, value = next(_payloads(sections[number]))
        if not isinstance(value, dict):
            found.append((line, f"§{number} json fence is not an object"))
        elif number == 1:
            for key in _REQUIRED_KEYS:
                if not value.get(key):
                    found.append((line, f"schema key {key} is missing or empty"))
                elif problem := _type_problem(key, value[key]):
                    found.append((line, f"schema key {key} {problem}"))
    if not any(isinstance(value, dict) for _, value in _payloads(sections[4])):
        found.append((sections[4].headings[0][0], "§4 holds no error object"))
    if not any(True for _, value in _payloads(sections[3]) for _ in _nested_errors(value)):
        found.append((sections[3].headings[0][0], "§3 holds no nested error"))
    return [f"{sections[1].path}:{line}: precondition: {detail}" for line, detail in found]


def _command_words(invocation: str) -> str:
    match = _INVOCATION.search(invocation)
    return " ".join(match[1].split()) if match else ""


def _leaves(tree: Any, prefix: tuple[str, ...] = ()) -> Iterator[str]:
    if isinstance(tree, dict):
        for key, child in tree.items():
            yield from _leaves(child, (*prefix, key))
    else:
        yield " ".join(prefix)


def _invocations(section: Doc) -> Iterator[tuple[int, str]]:
    lines = list(section.prose)
    for fence in section.fences:
        lines.extend(enumerate(fence.body, start=fence.line + 1))
    for number, text in sorted(lines):
        for match in _INVOCATION.finditer(text):
            if match[1]:
                yield number, " ".join(match[1].split())


def _locate(section: Doc, needle: str) -> str:
    """`file:line` of the first schema line that holds `needle`, else of the fence."""
    fence = section.fences[0]
    offset = next((n for n, text in enumerate(fence.body, start=1) if needle in text), 0)
    return f"{section.path}:{fence.line + offset}"


def _check_error(section: Doc, schema: dict[str, Any], owner: str, error: Any) -> list[str]:
    """The error's code and exit are declared at tool level."""
    if not isinstance(error, dict):
        where = _locate(section, json.dumps(error))
        return [f"{where}: catalog-code: {owner}: {error!r} is not an object"]
    problems = []
    code, status = error.get("code"), error.get("exit")
    if code not in schema["symbolic_error_codes"]:
        where = _locate(section, f'"code": "{code}"')
        detail = f"{owner}: {code} is not in symbolic_error_codes"
        problems.append(f"{where}: catalog-code: {detail}")
    if not isinstance(status, int) or str(status) not in schema["exit_codes"]:
        where = _locate(section, f'"exit": {status}')
        detail = f"{owner}: {code} exit {status} is not in exit_codes"
        problems.append(f"{where}: catalog-exit: {detail}")
    return problems


def _check_error_sets(section: Doc, schema: dict[str, Any]) -> list[str]:
    """Every shared set holds declared errors, whether or not an entry names it."""
    problems = []
    for name, errors in _mapping(schema, "error_sets").items():
        owner = f"error set {name!r}"
        where = _locate(section, f'"{name}"')
        if not errors or not isinstance(errors, list):
            problems.append(f"{where}: catalog-code: {owner} is empty or not a list")
            continue
        for error in errors:
            if isinstance(error, dict) and "error_set" in error:
                problems.append(f"{where}: catalog-code: {owner} holds a reference")
            else:
                problems.extend(_check_error(section, schema, owner, error))
    return problems


def _mapping(schema: dict[str, Any], key: str) -> dict[str, Any]:
    """The schema's map of shared definitions under `key`; empty when it is not a map."""
    value = schema.get(key)
    return value if isinstance(value, dict) else {}


def _check_catalog(section: Doc, schema: dict[str, Any]) -> list[str]:
    """Invariants 1 and 2: each command's error codes and exits are declared.

    `{"error_set": NAME}` stands for every error in that set, which is checked on its own.
    """
    problems = _check_error_sets(section, schema)
    sets = _mapping(schema, "error_sets")
    for command in schema["commands"]:
        name = _command_words(command.get("canonical_invocation_path", ""))
        where = _locate(section, f'"canonical_invocation_path": "widgetctl {name}')
        errors = command.get("errors_possible")
        if not errors or not isinstance(errors, list):
            detail = "errors_possible is missing, empty, or not a list"
            problems.append(f"{where}: catalog-code: {name}: {detail}")
            continue
        resolved: list[Any] = []
        for error in errors:
            if not isinstance(error, dict) or "error_set" not in error:
                problems.extend(_check_error(section, schema, name, error))
                resolved.append(error)
                continue
            target = error["error_set"]
            if len(error) > 1:
                detail = f"reference to error set {target!r} has other keys"
                problems.append(f"{where}: catalog-code: {name}: {detail}")
            if not isinstance(target, str) or target not in sets:
                detail = f"{target!r} is not in error_sets"
                problems.append(f"{where}: catalog-code: {name}: {detail}")
            elif isinstance(sets[target], list):
                resolved.extend(sets[target])
        exits: dict[str, set[str]] = {}
        for error in resolved:
            if isinstance(error, dict) and "code" in error:
                exits.setdefault(str(error["code"]), set()).add(str(error.get("exit")))
        for code, statuses in exits.items():
            if len(statuses) > 1:
                detail = f"{code} has different exits: {', '.join(sorted(statuses))}"
                problems.append(f"{where}: catalog-exit: {name}: {detail}")
    return problems


def _check_entries(section: Doc, schema: dict[str, Any]) -> list[str]:
    """Every entry has a stdin contract that declares `reads`, and every output has a shape."""
    problems = []
    contracts = _mapping(schema, "stdin_contracts")
    for command in schema["commands"]:
        name = _command_words(command.get("canonical_invocation_path", ""))
        where = _locate(section, f'"canonical_invocation_path": "widgetctl {name}')
        stdin = command.get("stdin_contract")
        if stdin is None:
            detail = "stdin_contract is missing or null"
            problems.append(f"{where}: stdin-contract: {name}: {detail}")
        elif isinstance(stdin, str) and stdin not in contracts:
            detail = f"{stdin!r} is not in stdin_contracts"
            problems.append(f"{where}: stdin-contract: {name}: {detail}")
        else:
            resolved = contracts[stdin] if isinstance(stdin, str) else stdin
            if not isinstance(resolved, dict) or "reads" not in resolved:
                detail = "stdin_contract does not declare reads"
                problems.append(f"{where}: stdin-contract: {name}: {detail}")
        outputs = {"output": command.get("output"), **_mapping(command, "alternate_outputs")}
        for label, output in outputs.items():
            if not isinstance(output, dict) or not output.get("shape"):
                problems.append(f"{where}: output-shape: {name}: {label} has no shape")
    return problems


def _check_profiles(section: Doc, schema: dict[str, Any]) -> list[str]:
    """Invariant 3: every flag a profile or an `implies` names is a global flag."""
    problems = []
    declared = {flag["name"] for flag in schema["global_flags"] if flag.get("name")}
    sources = {profile: schema.get(profile) for profile in _PROFILES}
    for profile, flags in sources.items():
        if not flags:
            where = _locate(section, "{")
            problems.append(f"{where}: profile-flags: {profile} is missing or empty")
    if not any(flag.get("implies") for flag in schema["global_flags"]):
        where = _locate(section, '"global_flags"')
        problems.append(f"{where}: profile-flags: no global_flags entry has a non-empty implies")
    for index, flag in enumerate(schema["global_flags"]):
        name = flag.get("name")
        if not name:
            where = _locate(section, '"global_flags"')
            problems.append(f"{where}: profile-flags: global_flags[{index}] has no name")
        sources[f"{name or f'global_flags[{index}]'} implies"] = flag.get("implies")
    for source, flags in sources.items():
        for flag in flags or []:
            if flag not in declared:
                where = _locate(section, f'"{flag}"')
                detail = f"{source}: {flag} is not in global_flags"
                problems.append(f"{where}: profile-flags: {detail}")
    return problems


def _check_fingerprint(section: Doc, schema: dict[str, Any]) -> list[str]:
    """Invariant 4: the §2 payload repeats the schema's fingerprint fields."""
    problems = []
    line, payload = next(_payloads(section))
    for name in _FINGERPRINT_FIELDS:
        missing = [f"§{n}" for n, value in ((1, schema), (2, payload)) if name not in value]
        if missing:
            detail = f"{name} is missing from {' and '.join(missing)}"
        elif schema[name] != payload[name]:
            detail = f"{name} differs: §1 {schema[name]!r}, §2 {payload[name]!r}"
        else:
            continue
        problems.append(f"{section.path}:{line}: fingerprint: {detail}")
    return problems


def _check_errors(sections: dict[int, Doc], codes: list[str]) -> list[str]:
    """Invariant 5: §4 error objects and nested §3 errors."""
    errors = [
        (3, line, error)
        for line, value in _payloads(sections[3])
        for error in _nested_errors(value)
    ]
    errors += [(4, line, value) for line, value in _payloads(sections[4])]
    problems = []
    for number, line, error in errors:
        if not isinstance(error, dict):
            details = ["is not an object"]
        else:
            required = ("code", "message", "temporary")
            details = [f"lacks {key}" for key in required if key not in error]
            if "code" in error and error["code"] not in codes:
                details.append(f"code {error['code']} is not in symbolic_error_codes")
        problems.extend(
            f"{sections[number].path}:{line}: error-object: §{number} error {detail}"
            for detail in details
        )
    return problems


def _check_commands(sections: dict[int, Doc]) -> list[str]:
    """Invariant 6: tree leaves, schema entries, and invoked commands agree."""
    schema_line, schema = next(_payloads(sections[1]))
    leaves = set(_leaves(schema.get("command_tree", {})))
    entries = Counter(
        _command_words(command.get("canonical_invocation_path", ""))
        for command in schema["commands"]
    )
    # Hardcoded: §1 is the output of `widgetctl schema`, so that command is always invoked.
    invoked = {"schema": schema_line}
    for number in (3, 4):
        for line, name in _invocations(sections[number]):
            invoked.setdefault(name, line)

    found: list[tuple[int, str]] = []
    for name, count in entries.items():
        if count > 1:
            found.append((schema_line, f"{name!r} has {count} commands[] entries"))
        if name not in leaves:
            found.append((schema_line, f"{name!r} entry has no command_tree leaf"))
    for name in sorted(leaves - entries.keys() - LEAF_WITHOUT_ENTRY):
        found.append((schema_line, f"{name!r} leaf has no commands[] entry"))
    for name, line in invoked.items():
        if name not in leaves | INVOKED_WITHOUT_LEAF:
            found.append((line, f"invoked command {name!r} is not a command_tree leaf"))
    for name in sorted(LEAF_WITHOUT_ENTRY - (leaves - entries.keys())):
        found.append((schema_line, f"stale exception {name!r} in LEAF_WITHOUT_ENTRY"))
    for name in sorted(INVOKED_WITHOUT_LEAF - (invoked.keys() - leaves)):
        found.append((schema_line, f"stale exception {name!r} in INVOKED_WITHOUT_LEAF"))
    return [f"{sections[1].path}:{line}: command-inventory: {detail}" for line, detail in found]


def _sentences(doc: Doc) -> Iterator[list[tuple[int, str]]]:
    """Each sentence as (line, text) pieces; a paragraph's lines are joined first."""
    sentence: list[tuple[int, str]] = []
    previous = 0
    for number, line in doc.prose:
        starts_block = (
            not line
            or number != previous + 1
            or line.startswith("|")
            or _HEADING.match(line)
            or _LIST_ITEM.match(line)
        )
        if starts_block and sentence:
            yield sentence
            sentence = []
        previous = number
        start = 0
        for end in _SENTENCE_END.finditer(f"{line} "):
            sentence.append((number, line[start : end.end()]))
            yield sentence
            sentence = []
            start = end.end()
        if line[start:]:
            sentence.append((number, line[start:]))
        if _HEADING.match(line) and sentence:
            yield sentence
            sentence = []
    if sentence:
        yield sentence


def _match_name(rest: str, headings: list[str]) -> str | None:
    """The longest heading, without its number, that `rest` starts with."""
    names = sorted((_NUMBER.sub("", text) for text in headings), key=len, reverse=True)
    return next((n for n in names if re.match(rf"{re.escape(n)}(?!\w)", rest)), None)


class _Resolver:
    """Look up citation targets, reading each cited file once."""

    def __init__(self) -> None:
        self._headings: dict[Path, list[str] | None] = {}

    def _read(self, path: Path) -> list[str] | None:
        if path not in self._headings:
            self._headings[path] = (
                [text for _, _, text in _parse(path).headings] if path.is_file() else None
            )
        return self._headings[path]

    def resolve(
        self, source: Path, line: int, targets: list[Path], number: str, rest: str
    ) -> Citation:
        """Find `§number`, or `§ rest` when number is empty, in the first target that has it."""
        for path in targets:
            texts = self._read(path) or []
            if number:
                name = number if any(text.startswith(f"{number}. ") for text in texts) else None
            else:
                name = _match_name(rest, texts)
            if name:
                return Citation(source, line, f"§{name}" if number else f"§ {name}", path, "")
        # Quote up to the next punctuation; where the name was meant to end is unknown.
        token = f"§{number}" if number else f"§ {re.split(r'[,.;:()]', rest)[0][:40].strip()}"
        missing = [path for path in targets if self._read(path) is None]
        if missing:
            problem = f"linked file does not exist: {missing[0]}"
        else:
            problem = f"no such heading in {' or '.join(path.name for path in targets)}"
        return Citation(source, line, token, None, problem)


def _file_citations(source: Path, resolver: _Resolver) -> Iterator[Citation]:
    doc = _parse(source)
    headings = {number for number, _, _ in doc.headings}
    last_link: Path | None = None  # the last link so far under this heading
    for sentence in _sentences(doc):
        if sentence[0][0] in headings:
            last_link = None
        linked: Path | None = None  # the last link so far in this sentence
        text = " ".join(piece for _, piece in sentence)
        lines = [number for number, piece in sentence for _ in range(len(piece) + 1)]
        # Blank out list-step references, keeping offsets.
        text = _WORKFLOW_STEP.sub(lambda match: " " * len(match[0]), text)
        for event in _LINK_OR_CITATION.finditer(text):
            if event["target"]:
                target = event["target"].split("#", 1)[0]
                if target and not _EXTERNAL.match(event["target"]):
                    linked = last_link = (source.parent / target).resolve()
                continue
            line = lines[event.start()]
            targets = [linked] if linked else [source, *([last_link] if last_link else [])]
            if event["first"]:
                first, last = int(event["first"]), int(event["last"] or event["first"])
                if first > last:
                    yield Citation(source, line, event[0], None, "malformed citation")
                for number in range(first, last + 1):
                    yield resolver.resolve(source, line, targets, str(number), "")
            elif text[event.end() :][:1].isspace():
                yield resolver.resolve(source, line, targets, "", text[event.end() :].lstrip())
            else:
                token = text[event.start() :].split()[0].rstrip(".,;:)")
                yield Citation(source, line, token, None, "malformed citation")


def citations(skill_dir: Path) -> list[Citation]:
    """Every § citation in SKILL.md and references/*.md, resolved or not."""
    resolver = _Resolver()
    sources = [skill_dir / "SKILL.md", *sorted((skill_dir / "references").glob("*.md"))]
    return [c for path in sources if path.is_file() for c in _file_citations(path, resolver)]


def check(skill_dir: Path) -> list[str]:
    """Return one `file:line: invariant: detail` string per violation."""
    problems: list[str] = []
    examples = skill_dir / "references" / "examples.md"
    for path in (skill_dir / "SKILL.md", examples):
        if not path.is_file():
            problems.append(f"{path}:1: precondition: file does not exist")
    if examples.is_file():
        sections, unmet = _find_sections(_parse(examples))
        # Each step reads what the one before it established.
        unmet = unmet or _check_fences(sections) or _check_contents(sections)
        problems.extend(unmet)
        if not unmet:
            schema = next(_payloads(sections[1]))[1]
            problems.extend(_check_catalog(sections[1], schema))
            problems.extend(_check_entries(sections[1], schema))
            problems.extend(_check_profiles(sections[1], schema))
            problems.extend(_check_fingerprint(sections[2], schema))
            problems.extend(_check_errors(sections, schema["symbolic_error_codes"]))
            problems.extend(_check_commands(sections))
    problems.extend(
        f"{c.path}:{c.line}: citation: {c.token}: {c.problem}"
        for c in citations(skill_dir)
        if c.resolved is None
    )
    return problems


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    problems = check(Path(argv[0]))
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
