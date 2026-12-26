"""Mutation tests for check_examples.py: each broken skill must name the broken invariant."""

import importlib
import re
from collections import Counter
from pathlib import Path

import pytest

SKILL = Path(__file__).resolve().parent.parent
EXAMPLES = "references/examples.md"

# The smallest skill that satisfies every invariant. The mutation tests break this one
# and not the live skill, so an edit to the live worked example cannot break them.
FROZEN = {
    "SKILL.md": """\
# Widget skill

## Workflow

Apply [guide.md](references/guide.md) § Output, and § Shell Safety.
The framing rule is in § Output.
Ship the tests in [guide.md](references/guide.md) § Tests.
Work through [guide.md](references/guide.md) §1-3.
""",
    "references/guide.md": """\
# Guide

## 1. Read

## 2. Build

## 3. Review

## Output

## Shell Safety

## Tests
""",
    EXAMPLES: """\
# Examples

## 1. Schema

```json
{
  "schema_version": "1.0",
  "fingerprint": "wgt-a1b2c3d4",
  "fingerprint_scope": "schema-contract",
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "global_flags": [
    {"name": "--machine", "implies": ["--json"]},
    {"name": "--json"},
    {"name": "--isolated"},
    {"name": "--no-config"}
  ],
  "command_tree": {
    "schema": "widgetctl schema",
    "widget": {
      "get": "widgetctl widget get <id>",
      "delete": "widgetctl widget delete <id>"
    }
  },
  "exit_codes": {"0": "success", "1": "generic", "2": "usage", "3": "not found"},
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "WIDGET_NOT_FOUND"],
  "stdin_contracts": {"not-read": {"reads": false}},
  "commands": [
    {
      "canonical_invocation_path": "widgetctl widget get <id>",
      "stdin_contract": "not-read",
      "output": {"class": "record", "shape": {"id": "string"}},
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1},
        {"code": "WIDGET_NOT_FOUND", "exit": 3}
      ]
    },
    {
      "canonical_invocation_path": "widgetctl widget delete <id>",
      "stdin_contract": {"reads": false},
      "output": {"class": "record", "shape": {"id": "string"}},
      "alternate_outputs": {"--dry-run": {"class": "record", "shape": {"dry_run": true}}},
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1}
      ]
    }
  ]
}
```

## 2. Fingerprint

What changes it is in [guide.md](guide.md) § Output.

```json
{
  "schema_version": "1.0",
  "fingerprint": "wgt-a1b2c3d4",
  "fingerprint_scope": "schema-contract"
}
```

## 3. Success payloads

Output of `widgetctl widget count`.

```json
3
```

Output of `widgetctl widget delete`.

```ndjson
{"id":"wgt_123","status":"deleted"}
{"id":"wgt_999","error":{"code":"WIDGET_NOT_FOUND","message":"Not found.","temporary":false}}
```

## 4. Error payloads

Error from `widgetctl widget get`.

```json
{
  "code": "VALIDATION_ERROR",
  "message": "Invalid id.",
  "temporary": false
}
```

## 5. Findings

Not checked.
""",
}
FROZEN_CITATIONS = 8

GET_LEAF = '      "get": "widgetctl widget get <id>",\n'
COMMANDS = '  "commands": [\n'


def _module():
    """Import per test, so a broken module fails tests and not collection."""
    return importlib.import_module("check_examples")


def _check(skill_dir: Path) -> list[str]:
    return _module().check(skill_dir)


@pytest.fixture
def skill(tmp_path, monkeypatch) -> Path:
    """The frozen skill on disk, with known gaps of its own in place of the live skill's."""
    root = tmp_path / "skill"
    (root / "references").mkdir(parents=True)
    for name, text in FROZEN.items():
        (root / name).write_text(text)
    monkeypatch.setattr(_module(), "LEAF_WITHOUT_ENTRY", {"schema"})
    monkeypatch.setattr(_module(), "INVOKED_WITHOUT_LEAF", {"widget count"})
    return root


def _edit(skill: Path, name: str, *edits: tuple[str, str], last: bool = False) -> None:
    """Apply each (old, new) to its first occurrence, or its last one."""
    path = skill / name
    text = path.read_text()
    for old, new in edits:
        assert old in text, f"mutation target not found: {old!r}"
        if last:
            head, _, tail = text.rpartition(old)
            text = head + new + tail
        else:
            text = text.replace(old, new, 1)
    path.write_text(text)


def _mutate(skill: Path, *edits: tuple[str, str], name: str = EXAMPLES, last: bool = False):
    _edit(skill, name, *edits, last=last)
    return _check(skill)


def _assert_only(problems: list[str], invariant: str, *details: str) -> None:
    """Only `invariant` fires, and one of its diagnostics holds every detail."""
    assert problems, "no violation reported"
    parsed = [re.fullmatch(r".+?\.md:\d+: ([a-z-]+): (.+)", problem) for problem in problems]
    assert all(parsed), problems
    assert {match.group(1) for match in parsed} == {invariant}, problems
    assert any(all(d in match.group(2) for d in details) for match in parsed), problems


def _entry(path: str) -> str:
    rest = (
        '"stdin_contract": "not-read", "output": {"shape": "integer"}, '
        '"errors_possible": [{"code": "INTERNAL", "exit": 1}]'
    )
    return f'    {{"canonical_invocation_path": "{path}", {rest}}},\n'


# The live skill: these two tests are the only ones that read it


def test_shipped_tree_is_clean():
    assert _check(SKILL) == []


def _count_citations(text: str) -> int:
    """§ signs outside fences and `Workflow §N`, with a range counted once per number."""
    text = re.sub(r"(?ms)^[ \t>]*(`{3,}|~{3,})[^\n]*\n.*?^[ \t>]*\1", "", text)
    dash = r" *[-\u2013] *§?"
    text = re.sub(rf"Workflow\s§\d+(?:{dash}\d+)?", "", text)
    text = re.sub(rf"§(\d+){dash}(\d+)", lambda m: "§" * max(1, int(m[2]) - int(m[1]) + 1), text)
    return text.count("§")


def test_shipped_citations_are_all_seen():
    """A grammar that matched nothing, or missed some, would otherwise pass silently."""
    sources = [SKILL / "SKILL.md", *sorted((SKILL / "references").glob("*.md"))]
    seen = Counter(citation.path for citation in _module().citations(SKILL))
    assert {p: seen[p] for p in sources} == {p: _count_citations(p.read_text()) for p in sources}
    assert seen.total() > 0


# The frozen skill


def test_frozen_skill_is_clean(skill):
    assert _check(skill) == []
    assert len(_module().citations(skill)) == FROZEN_CITATIONS


# Invariants 1 and 2: the per-command error catalog


def test_unknown_catalog_code(skill):
    problems = _mutate(
        skill, ('{"code": "WIDGET_NOT_FOUND", "exit": 3}', '{"code": "NOPE", "exit": 3}')
    )
    _assert_only(problems, "catalog-code", "NOPE")


def test_unknown_catalog_exit(skill):
    problems = _mutate(
        skill,
        ('{"code": "WIDGET_NOT_FOUND", "exit": 3}', '{"code": "WIDGET_NOT_FOUND", "exit": 42}'),
    )
    _assert_only(problems, "catalog-exit", "42")


def test_missing_catalog(skill):
    problems = _mutate(skill, ('"errors_possible"', '"errors"'))
    _assert_only(problems, "catalog-code", "widget get", "errors_possible")


@pytest.mark.parametrize(("last", "name"), [(False, "widget get"), (True, "widget delete")])
def test_empty_catalog(skill, last, name):
    old = '"errors_possible": ['
    problems = _mutate(skill, (old, '"errors_possible": [], "renamed": ['), last=last)
    _assert_only(problems, "catalog-code", name, "errors_possible")


# A shared error set: `errors_possible` names it with {"error_set": NAME}

SHARED_ITEM = '{"code": "WIDGET_NOT_FOUND", "exit": 3}'
SHARED = (
    (
        COMMANDS,
        '  "error_sets": {\n    "lookup": [\n'
        f"      {SHARED_ITEM}\n"
        '    ],\n    "unused": [\n      {"code": "INTERNAL", "exit": 1}\n    ]\n  },\n' + COMMANDS,
    ),
    (f"        {SHARED_ITEM}\n      ]", '        {"error_set": "lookup"}\n      ]'),
)


def test_shared_error_set_is_followed(skill):
    assert _mutate(skill, *SHARED) == []


def test_entry_with_only_a_shared_error_set(skill):
    assert _mutate(skill, *SHARED, ('        {"code": "INTERNAL", "exit": 1},\n', "")) == []


@pytest.mark.parametrize(
    ("item", "invariant", "detail"),
    [
        ('{"code": "NOPE", "exit": 3}', "catalog-code", "NOPE"),
        ('{"code": "VALIDATION_ERROR", "exit": 42}', "catalog-exit", "42"),
        ('{"error_set": "lookup"}', "catalog-code", "holds a reference"),
        ('"INTERNAL"', "catalog-code", "is not an object"),
    ],
    ids=["code", "exit", "nested-reference", "not-an-object"],
)
@pytest.mark.parametrize("name", ["lookup", "unused"])
def test_bad_item_in_an_error_set(skill, name, item, invariant, detail):
    """Checked whether or not an entry names the set."""
    old = f'"{name}": ['
    problems = _mutate(skill, *SHARED, (old, f"{old}{item}, "))
    _assert_only(problems, invariant, f"error set {name!r}", detail)
    assert len(problems) == 1


@pytest.mark.parametrize(
    "edit",
    [
        ('{"error_set": "lookup"}', '{"error_set": "gone"}'),
        ('{"error_set": "lookup"}', '{"error_set": ["lookup"]}'),
        ('"error_sets"', '"renamed"'),
        ('"error_sets": {', '"error_sets": ["lookup"], "renamed": {'),
    ],
    ids=["unknown-name", "name-not-a-string", "no-sets", "sets-not-an-object"],
)
def test_dangling_error_set(skill, edit):
    problems = _mutate(skill, *SHARED, edit)
    _assert_only(problems, "catalog-code", "widget get", "is not in error_sets")


@pytest.mark.parametrize("value", ["[]", '"WIDGET_NOT_FOUND"'], ids=["empty", "not-a-list"])
@pytest.mark.parametrize("name", ["lookup", "unused"])
def test_error_set_holds_no_errors(skill, name, value):
    problems = _mutate(skill, *SHARED, (f'"{name}": [', f'"{name}": {value}, "renamed": ['))
    _assert_only(problems, "catalog-code", f"error set {name!r}", "empty or not a list")


def test_same_code_with_different_exits(skill):
    """The inline error and the shared one disagree, and each exit is declared."""
    reference = '{"error_set": "lookup"}'
    edit = (reference, reference + ',\n        {"code": "WIDGET_NOT_FOUND", "exit": 1}')
    problems = _mutate(skill, *SHARED, edit)
    _assert_only(problems, "catalog-exit", "widget get", "WIDGET_NOT_FOUND", "different exits")


def test_reference_that_also_holds_a_code(skill):
    """The code beside the reference would otherwise go unchecked."""
    edit = ('{"error_set": "lookup"}', '{"error_set": "lookup", "code": "NOPE"}')
    _assert_only(_mutate(skill, *SHARED, edit), "catalog-code", "widget get", "other keys")


def test_catalog_that_is_not_a_list(skill):
    old = '"errors_possible": ['
    problems = _mutate(skill, (old, '"errors_possible": "lookup", "renamed": ['))
    _assert_only(problems, "catalog-code", "widget get", "errors_possible")


# Every entry's stdin reference resolves, and every output has a shape


@pytest.mark.parametrize(
    "edit",
    [
        ('"stdin_contract": "not-read"', '"stdin_contract": "gone"'),
        ('"stdin_contracts"', '"renamed"'),
        ('"stdin_contracts": {', '"stdin_contracts": ["not-read"], "renamed": {'),
    ],
    ids=["unknown-name", "no-contracts", "contracts-not-an-object"],
)
def test_dangling_stdin_contract(skill, edit):
    problems = _mutate(skill, edit)
    _assert_only(problems, "stdin-contract", "widget get", "is not in stdin_contracts")


@pytest.mark.parametrize(
    ("edit", "command"),
    [
        (('"stdin_contract": "not-read"', '"renamed": "not-read"'), "widget get"),
        (('"stdin_contract": {"reads": false}', '"renamed": {}'), "widget delete"),
        (('"stdin_contract": "not-read"', '"stdin_contract": null'), "widget get"),
    ],
    ids=["reference", "inline", "null"],
)
def test_entry_without_a_stdin_contract(skill, edit, command):
    _assert_only(_mutate(skill, edit), "stdin-contract", command, "stdin_contract is missing")


@pytest.mark.parametrize(
    ("edit", "details"),
    [
        (('"shape": {"id": "string"}', '"rule": "x"'), ("widget get", "output")),
        (('"shape": {"id": "string"}', '"shape": {}'), ("widget get", "output")),
        (('"output": {"class"', '"renamed": {"class"'), ("widget get", "output")),
        (('"shape": {"dry_run": true}', '"rule": "x"'), ("widget delete", "--dry-run")),
    ],
    ids=["missing", "empty", "no-output", "alternate"],
)
def test_output_without_a_shape(skill, edit, details):
    _assert_only(_mutate(skill, edit), "output-shape", *details, "shape")


# Invariant 3: profile flags are declared


@pytest.mark.parametrize(
    ("flag", "source"),
    [
        ("--machine", "canonical_machine_profile"),
        ("--isolated", "isolation_profile"),
        ("--json", "implies"),
    ],
)
def test_profile_flag_not_declared(skill, flag, source):
    lines = FROZEN[EXAMPLES].splitlines(True)
    line = next(x for x in lines if x.startswith(f'    {{"name": "{flag}"'))
    _assert_only(_mutate(skill, (line, "")), "profile-flags", source, flag)


@pytest.mark.parametrize("profile", ["canonical_machine_profile", "isolation_profile"])
def test_profile_missing(skill, profile):
    _assert_only(_mutate(skill, (f'"{profile}"', '"renamed"')), "profile-flags", profile)


@pytest.mark.parametrize(
    "edit",
    [
        ('"implies"', '"implied"'),
        ('"implies": ["--json"]', '"implies": []'),
    ],
    ids=["renamed", "empty"],
)
def test_no_flag_implies_another(skill, edit):
    _assert_only(_mutate(skill, edit), "profile-flags", "implies")


def test_global_flag_without_a_name(skill):
    problems = _mutate(skill, ('{"name": "--no-config"', '{"renamed": "--no-config"'))
    _assert_only(problems, "profile-flags", "global_flags[3]", "no name")


def test_null_implied_flag_is_not_matched_by_a_nameless_entry(skill):
    problems = _mutate(
        skill,
        ('{"name": "--no-config"', '{"renamed": "--no-config"'),
        ('"implies": ["--json"]', '"implies": [null]'),
    )
    _assert_only(problems, "profile-flags", "--machine implies", "None is not in global_flags")


# Invariant 4: the fingerprint payload matches the schema


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("schema_version", "1.0"),
        ("fingerprint", "wgt-a1b2c3d4"),
        ("fingerprint_scope", "schema-contract"),
    ],
)
def test_fingerprint_field_differs(skill, field, value):
    problems = _mutate(skill, (f'"{field}": "{value}"', f'"{field}": "{value}-changed"'), last=True)
    _assert_only(problems, "fingerprint", field, "differs")


def test_fingerprint_field_missing_from_both(skill):
    line = '  "schema_version": "1.0",\n'
    _assert_only(_mutate(skill, (line, ""), (line, "")), "fingerprint", "schema_version", "missing")


# Invariant 5: error objects


@pytest.mark.parametrize(
    ("edit", "details"),
    [
        (('id.",\n  "temporary": false', 'id."'), ("§4", "temporary")),
        ((',"temporary":false', ""), ("§3", "temporary")),
        (('"code": "VALIDATION_ERROR",\n', '"code": "NOPE",\n'), ("§4", "NOPE")),
        (('"code":"WIDGET_NOT_FOUND"', '"code":"NOPE"'), ("§3", "NOPE")),
    ],
    ids=["s4-temporary", "s3-temporary", "s4-code", "s3-code"],
)
def test_error_object(skill, edit, details):
    _assert_only(_mutate(skill, edit), "error-object", *details)


# Invariant 6: the three command inventories


def test_removed_leaf(skill):
    problems = _mutate(skill, (GET_LEAF, ""))
    _assert_only(problems, "command-inventory", "widget get", "entry has no command_tree leaf")


def test_leaf_without_entry(skill):
    problems = _mutate(
        skill, (GET_LEAF, GET_LEAF + '      "purge": "widgetctl widget purge <id>",\n')
    )
    _assert_only(problems, "command-inventory", "widget purge", "leaf has no commands[] entry")


def test_orphan_entry(skill):
    problems = _mutate(skill, (COMMANDS, COMMANDS + _entry("widgetctl widget purge <id>")))
    _assert_only(problems, "command-inventory", "widget purge", "entry has no command_tree leaf")


def test_schema_command_has_neither_leaf_nor_entry(skill, monkeypatch):
    """§1 is its output, so it is required though §3 and §4 never invoke it."""
    monkeypatch.setattr(_module(), "LEAF_WITHOUT_ENTRY", set())
    problems = _mutate(skill, ('    "schema": "widgetctl schema",\n', ""))
    _assert_only(problems, "command-inventory", "'schema'", "is not a command_tree leaf")


@pytest.mark.parametrize("before", ["## 4. ", "## 5. "], ids=["s3", "s4"])
def test_undeclared_invoked_command(skill, before):
    problems = _mutate(skill, (before, f"Run `widgetctl widget purge`.\n\n{before}"))
    _assert_only(problems, "command-inventory", "widget purge", "invoked command")


def test_undeclared_command_invoked_in_a_fence(skill):
    fence = "```sh\nwidgetctl widget purge ids.txt\n```\n\n"
    problems = _mutate(skill, ("## 4. ", f"{fence}## 4. "))
    _assert_only(problems, "command-inventory", "widget purge", "invoked command")


def test_duplicate_path(skill):
    problems = _mutate(skill, (COMMANDS, COMMANDS + _entry("widgetctl widget get <id>")))
    _assert_only(problems, "command-inventory", "widget get", "2 commands[] entries")


@pytest.mark.parametrize(
    ("edits", "name"),
    [
        ([(COMMANDS, COMMANDS + _entry("widgetctl schema [<command>]"))], "schema"),
        (
            [
                (GET_LEAF, GET_LEAF + '      "count": "widgetctl widget count",\n'),
                (COMMANDS, COMMANDS + _entry("widgetctl widget count")),
            ],
            "widget count",
        ),
        ([("`widgetctl widget count`", "it")], "widget count"),
    ],
    ids=["entry-added", "leaf-added", "no-longer-invoked"],
)
def test_stale_exception(skill, edits, name):
    _assert_only(_mutate(skill, *edits), "command-inventory", "stale exception", name)


# Invariant 7: citations


@pytest.mark.parametrize("heading", ["Output", "Shell Safety"], ids=["first", "later"])
def test_renamed_heading(skill, heading):
    """SKILL.md cites § Output, and § Shell Safety after a single link."""
    problems = _mutate(
        skill,
        (f"\n## {heading}\n", "\n## Renamed\n"),
        name="references/guide.md",
    )
    _assert_only(problems, "citation", f"§ {heading}", "guide.md")
    assert any("SKILL.md:" in problem for problem in problems)


def test_bad_section_number(skill):
    problems = _mutate(
        skill,
        ("(references/guide.md) §1-3", "(references/guide.md) §9"),
        name="SKILL.md",
    )
    _assert_only(problems, "citation", "§9", "guide.md")


def test_missing_linked_file(skill):
    problems = _mutate(
        skill,
        ("(references/guide.md) § Tests", "(references/gone.md) § Tests"),
        name="SKILL.md",
    )
    _assert_only(problems, "citation", "gone.md", "does not exist")


def test_link_in_an_earlier_section_is_not_a_fallback(skill):
    bare = "The framing rule"
    problems = _mutate(skill, (bare, f"### Later\n\n{bare}"), name="SKILL.md")
    _assert_only(problems, "citation", "§ Output", "no such heading in SKILL.md")


ONE_TWO = [("§1", "a.md"), ("§2", "a.md")]


def _cite(tmp_path: Path, text: str) -> list[tuple[str, str | None]]:
    """(token, resolved file name or None) per citation in a small SKILL.md."""
    (tmp_path / "references").mkdir()
    (tmp_path / "references/a.md").write_text("# A\n## 1. One\n## 2. Two\n## Output\n## Tests\n")
    (tmp_path / "references/b.md").write_text("# B\n## Output\n## Output And Errors\n")
    (tmp_path / "references/c.md").write_text("# C\n## 1. One\n## 3. Three\n")
    (tmp_path / "SKILL.md").write_text(f"# S\n## Tests\n\n{text}\n")
    return [
        (c.token, c.resolved.name if c.resolved else None) for c in _module().citations(tmp_path)
    ]


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("[a](references/a.md) § Output and § Two.", [("§ Output", "a.md"), ("§ Two", "a.md")]),
        ("[b](references/b.md) § Output And Errors.", [("§ Output And Errors", "b.md")]),
        ("[a](references/a.md), [b](references/b.md) § Output.", [("§ Output", "b.md")]),
        # No link in the sentence: this file first, then the last linked file.
        ("See [a](references/a.md). Then § Tests.", [("§ Tests", "SKILL.md")]),
        ("See [a](references/a.md). Then § Output.", [("§ Output", "a.md")]),
        # A sentence that has a link does not fall back to this file.
        ("[b](references/b.md) § Tests.", [("§ Tests", None)]),
        # A sentence wrapped over two lines keeps its link.
        ("See [a](references/a.md)\n§ Tests.", [("§ Tests", "a.md")]),
        ("[a](references/a.md) §1-2.", [("§1", "a.md"), ("§2", "a.md")]),
        # A range cites every number in it, not only its ends.
        ("[a](references/a.md) §0\u2013§3.", [("§0", None), *ONE_TWO, ("§3", None)]),
        ("[c](references/c.md) §1-3.", [("§1", "c.md"), ("§2", None), ("§3", "c.md")]),
        ("[a](references/a.md) §2-1.", [("§2-1", None)]),
        ("[a](references/a.md) § Outputs.", [("§ Outputs", None)]),
        ("[a](references/a.md) Workflow §9.", []),
        ("```text\n[a](references/a.md) § Nope\n```", []),
        ("A stray §x.", [("§x", None)]),
    ],
)
def test_citation_grammar(tmp_path, text, expected):
    assert _cite(tmp_path, text) == expected


# Preconditions


@pytest.mark.parametrize("number", [1, 2, 3, 4])
def test_section_heading_missing(skill, number):
    problems = _mutate(skill, (f"\n## {number}. ", "\n## "))
    _assert_only(problems, "precondition", f"§{number}", "0 headings")


@pytest.mark.parametrize("number", [1, 2, 3, 4])
def test_section_heading_duplicated(skill, number):
    problems = _mutate(skill, ("\n## 5. ", f"\n## {number}. Again\n\n## 5. "))
    _assert_only(problems, "precondition", f"§{number}", "2 headings")


@pytest.mark.parametrize(("number", "following"), [(1, "\n## 2. "), (2, "\n## 3. ")])
def test_section_with_two_json_fences(skill, number, following):
    problems = _mutate(skill, (following, f"\n```json\n{{}}\n```\n{following}"))
    _assert_only(problems, "precondition", f"§{number}", "2 json fences")


@pytest.mark.parametrize(("number", "last"), [(1, False), (2, True)])
def test_section_without_a_json_fence(skill, number, last):
    opening = '```json\n{\n  "schema_version"'
    problems = _mutate(skill, (opening, opening.replace("json", "text")), last=last)
    _assert_only(problems, "precondition", f"§{number}", "0 json fences")


def test_unparseable_fence(skill):
    problems = _mutate(skill, ('"schema_version": "1.0",', '"schema_version": "1.0",,'))
    _assert_only(problems, "precondition", "does not parse")


@pytest.mark.parametrize("key", ["commands", "global_flags", "symbolic_error_codes", "exit_codes"])
def test_schema_key_missing(skill, key):
    _assert_only(_mutate(skill, (f'  "{key}": ', '  "renamed": ')), "precondition", key)


@pytest.mark.parametrize("key", ["commands", "global_flags", "symbolic_error_codes", "exit_codes"])
def test_schema_key_empty(skill, key):
    problems = _mutate(skill, (f'  "{key}": ', f'  "{key}": [], "renamed": '))
    _assert_only(problems, "precondition", key)


@pytest.mark.parametrize(
    ("key", "value"),
    [
        ("commands", '{"a": 1}'),
        ("commands", '["widget get"]'),
        ("global_flags", '{"--machine": {}}'),
        ("global_flags", '["--machine"]'),
        ("symbolic_error_codes", "1"),
        ("exit_codes", "1"),
    ],
)
def test_schema_key_of_the_wrong_type(skill, key, value):
    problems = _mutate(skill, (f'  "{key}": ', f'  "{key}": {value}, "renamed": '))
    _assert_only(problems, "precondition", key, "is not")
    assert len(problems) == 1


@pytest.mark.parametrize(
    ("number", "language", "rest", "last"),
    [
        (1, "json", '{\n  "schema_version"', False),
        (2, "json", '{\n  "schema_version"', True),
        (3, "ndjson", "", False),
    ],
)
def test_fence_info_string_carries_more_than_the_language(skill, number, language, rest, last):
    """check_fences.py skips such a fence, so nothing would reject a NaN in it."""
    info = f"{language} title=x"
    edit = (f"```{language}\n{rest}", f"```{info}\n{rest}")
    problems = _mutate(skill, edit, last=last)
    _assert_only(problems, "precondition", f"§{number}", repr(info), f"expected {language!r}")
    assert len(problems) == 1


@pytest.mark.parametrize("info", ["jsonc", "", "json title=x", "JSON"])
def test_section_4_fence_not_tagged_json(skill, info):
    """Such a fence could hide an unknown code from the error-object check."""
    old = '```json\n{\n  "code": "VALIDATION_ERROR"'
    problems = _mutate(skill, (old, f'```{info}\n{{\n  "code": "NOPE"'))
    _assert_only(problems, "precondition", "§4", repr(info), "expected 'json'")
    assert len(problems) == 1


@pytest.mark.parametrize("info", ["jsonc", "", "text"])
@pytest.mark.parametrize(
    "body",
    ['{"error":{"code":"NOPE","message":"x"}}', '[\n  {"error": {"code": "NOPE"}}\n]'],
    ids=["object", "array"],
)
def test_section_3_payload_not_tagged_json(skill, info, body):
    """Such a fence would be skipped, and so hide an unknown code."""
    problems = _mutate(skill, ("## 4. ", f"```{info}\n{body}\n```\n\n## 4. "))
    _assert_only(problems, "precondition", "§3", repr(info), "expected 'json' or 'ndjson'")
    assert len(problems) == 1


def test_no_error_object_in_section_4(skill):
    path = skill / EXAMPLES
    head, heading, tail = path.read_text().partition("\n## 4. ")
    assert heading
    path.write_text(head + heading + re.sub(r"(?s)```json\n.*?\n```\n", "", tail))
    _assert_only(_check(skill), "precondition", "§4", "error object")


def test_no_nested_error_in_section_3(skill):
    problems = _mutate(skill, ('"id":"wgt_999","error":{', '"id":"wgt_999","problem":{'))
    _assert_only(problems, "precondition", "§3", "nested error")


def test_missing_examples_file(skill):
    (skill / EXAMPLES).unlink()
    assert any("examples.md:1: precondition: " in problem for problem in _check(skill))


def test_main_exit_codes(skill, capsys):
    assert _module().main([str(skill)]) == 0
    _edit(skill, EXAMPLES, (GET_LEAF, ""))
    assert _module().main([str(skill)]) == 1
    assert "command-inventory" in capsys.readouterr().out
    assert _module().main([]) not in (0, 1)


@pytest.mark.parametrize(
    ("edit", "command"),
    [
        (('"stdin_contract": {"reads": false}', '"stdin_contract": false'), "widget delete"),
        (('"stdin_contract": {"reads": false}', '"stdin_contract": {}'), "widget delete"),
        (('"not-read": {"reads": false}', '"not-read": null'), "widget get"),
        (('"not-read": {"reads": false}', '"not-read": []'), "widget get"),
        (('"not-read": {"reads": false}', '"not-read": {"can_block": false}'), "widget get"),
    ],
    ids=["inline-false", "inline-empty", "shared-null", "shared-list", "shared-without-reads"],
)
def test_stdin_contract_that_does_not_declare_reads(skill, edit, command):
    _assert_only(_mutate(skill, edit), "stdin-contract", command, "does not declare reads")
