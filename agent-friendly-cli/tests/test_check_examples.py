"""Mutation tests for check_examples.py: each broken copy must name the broken invariant."""

import importlib
import re
import shutil
from pathlib import Path

import pytest

SKILL = Path(__file__).resolve().parent.parent
EXAMPLES = "references/examples.md"
# A grammar that matches nothing would pass silently, so the shipped count is pinned.
# Update it when a citation is added or removed.
SHIPPED_CITATIONS = 40

GET_LEAF = '      "get": "widgetctl widget get <id>",\n'
COMMANDS = '  "commands": [\n'


def _module():
    """Import per test, so a broken module fails tests and not collection."""
    return importlib.import_module("check_examples")


def _check(skill_dir: Path) -> list[str]:
    return _module().check(skill_dir)


def _copy(tmp_path: Path) -> Path:
    skill = tmp_path / "skill"
    shutil.copytree(SKILL / "references", skill / "references")
    shutil.copy(SKILL / "SKILL.md", skill / "SKILL.md")
    return skill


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


def _mutate(tmp_path: Path, *edits: tuple[str, str], name: str = EXAMPLES, last: bool = False):
    skill = _copy(tmp_path)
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
    errors = '[{"code": "INTERNAL", "exit": 1}]'
    return f'    {{"canonical_invocation_path": "{path}", "errors_possible": {errors}}},\n'


def test_shipped_tree_is_clean():
    assert _check(SKILL) == []


# Invariants 1 and 2: the per-command error catalog


def test_unknown_catalog_code(tmp_path):
    problems = _mutate(
        tmp_path, ('{"code": "WIDGET_NOT_FOUND", "exit": 3}', '{"code": "NOPE", "exit": 3}')
    )
    _assert_only(problems, "catalog-code", "NOPE")


def test_unknown_catalog_exit(tmp_path):
    problems = _mutate(
        tmp_path,
        ('{"code": "WIDGET_NOT_FOUND", "exit": 3}', '{"code": "WIDGET_NOT_FOUND", "exit": 42}'),
    )
    _assert_only(problems, "catalog-exit", "42")


def test_missing_catalog(tmp_path):
    problems = _mutate(tmp_path, ('"errors_possible"', '"errors"'))
    _assert_only(problems, "catalog-code", "widget get", "errors_possible")


@pytest.mark.parametrize(("last", "name"), [(False, "widget get"), (True, "widget delete")])
def test_empty_catalog(tmp_path, last, name):
    old = '"errors_possible": ['
    problems = _mutate(tmp_path, (old, '"errors_possible": [], "renamed": ['), last=last)
    _assert_only(problems, "catalog-code", name, "errors_possible")


# Invariant 3: profile flags are declared


@pytest.mark.parametrize(
    ("flag", "source"),
    [
        ("--machine", "canonical_machine_profile"),
        ("--isolated", "isolation_profile"),
        ("--no-progress", "implies"),
    ],
)
def test_profile_flag_not_declared(tmp_path, flag, source):
    text = (SKILL / EXAMPLES).read_text()
    line = next(x for x in text.splitlines(True) if x.startswith(f'    {{"name": "{flag}"'))
    _assert_only(_mutate(tmp_path, (line, "")), "profile-flags", source, flag)


@pytest.mark.parametrize("profile", ["canonical_machine_profile", "isolation_profile"])
def test_profile_missing(tmp_path, profile):
    _assert_only(_mutate(tmp_path, (f'"{profile}"', '"renamed"')), "profile-flags", profile)


@pytest.mark.parametrize(
    "edit",
    [
        ('"implies"', '"implied"'),
        ('"implies": ["--json", "--no-progress"]', '"implies": []'),
    ],
    ids=["renamed", "empty"],
)
def test_no_flag_implies_another(tmp_path, edit):
    _assert_only(_mutate(tmp_path, edit), "profile-flags", "implies")


def test_global_flag_without_a_name(tmp_path):
    problems = _mutate(tmp_path, ('{"name": "--no-config"', '{"renamed": "--no-config"'))
    _assert_only(problems, "profile-flags", "global_flags[4]", "no name")


def test_null_implied_flag_is_not_matched_by_a_nameless_entry(tmp_path):
    problems = _mutate(
        tmp_path,
        ('{"name": "--no-config"', '{"renamed": "--no-config"'),
        ('"implies": ["--json", "--no-progress"]', '"implies": [null]'),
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
def test_fingerprint_field_differs(tmp_path, field, value):
    problems = _mutate(
        tmp_path, (f'"{field}": "{value}"', f'"{field}": "{value}-changed"'), last=True
    )
    _assert_only(problems, "fingerprint", field, "differs")


def test_fingerprint_field_missing_from_both(tmp_path):
    line = '  "schema_version": "1.0",\n'
    _assert_only(
        _mutate(tmp_path, (line, ""), (line, "")), "fingerprint", "schema_version", "missing"
    )


# Invariant 5: error objects


@pytest.mark.parametrize(
    ("edit", "details"),
    [
        (('deleted.",\n  "temporary": false', 'deleted."'), ("§4", "temporary")),
        ((',"temporary":false', ""), ("§3", "temporary")),
        (('"code": "VALIDATION_ERROR",\n', '"code": "NOPE",\n'), ("§4", "NOPE")),
        (('"code":"WIDGET_NOT_FOUND"', '"code":"NOPE"'), ("§3", "NOPE")),
    ],
    ids=["s4-temporary", "s3-temporary", "s4-code", "s3-code"],
)
def test_error_object(tmp_path, edit, details):
    _assert_only(_mutate(tmp_path, edit), "error-object", *details)


# Invariant 6: the three command inventories


def test_removed_leaf(tmp_path):
    problems = _mutate(tmp_path, (GET_LEAF, ""))
    _assert_only(problems, "command-inventory", "widget get", "entry has no command_tree leaf")


def test_leaf_without_entry(tmp_path):
    problems = _mutate(
        tmp_path, (GET_LEAF, GET_LEAF + '      "purge": "widgetctl widget purge <id>",\n')
    )
    _assert_only(problems, "command-inventory", "widget purge", "leaf has no commands[] entry")


def test_orphan_entry(tmp_path):
    problems = _mutate(tmp_path, (COMMANDS, COMMANDS + _entry("widgetctl widget purge <id>")))
    _assert_only(problems, "command-inventory", "widget purge", "entry has no command_tree leaf")


@pytest.mark.parametrize("before", ["## 4. ", "## 5. "], ids=["s3", "s4"])
def test_undeclared_invoked_command(tmp_path, before):
    problems = _mutate(tmp_path, (before, f"Run `widgetctl widget purge`.\n\n{before}"))
    _assert_only(problems, "command-inventory", "widget purge", "invoked command")


def test_undeclared_command_invoked_in_a_fence(tmp_path):
    fence = "```sh\nwidgetctl widget purge ids.txt\n```\n\n"
    problems = _mutate(tmp_path, ("## 4. ", f"{fence}## 4. "))
    _assert_only(problems, "command-inventory", "widget purge", "invoked command")


def test_duplicate_path(tmp_path):
    problems = _mutate(tmp_path, (COMMANDS, COMMANDS + _entry("widgetctl widget get <id>")))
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
        ([("`widgetctl widget export --output out.json --machine`", "it")], "widget export"),
    ],
    ids=["entry-added", "leaf-added", "no-longer-invoked"],
)
def test_stale_exception(tmp_path, edits, name):
    _assert_only(_mutate(tmp_path, *edits), "command-inventory", "stale exception", name)


# Invariant 7: citations


def test_shipped_citation_count():
    count = len(_module().citations(SKILL))
    assert count == SHIPPED_CITATIONS, (
        f"found {count} § citations, expected {SHIPPED_CITATIONS}: confirm that the new or removed "
        "citation is one the checker counts and resolves, then update SHIPPED_CITATIONS"
    )


@pytest.mark.parametrize("heading", ["Command Model", "Shell Safety"], ids=["first", "later"])
def test_renamed_heading(tmp_path, heading):
    """design-workflow.md cites § Command Model, § Shell Safety, ... after a single link."""
    problems = _mutate(
        tmp_path,
        (f"\n## {heading}\n", "\n## Renamed\n"),
        name="references/contract-checklist.md",
    )
    _assert_only(problems, "citation", f"§ {heading}", "contract-checklist.md")
    assert any("design-workflow.md:" in problem for problem in problems)


def test_bad_section_number(tmp_path):
    problems = _mutate(
        tmp_path,
        ("(references/review-workflow.md) §0", "(references/review-workflow.md) §9"),
        name="SKILL.md",
    )
    _assert_only(problems, "citation", "§9", "review-workflow.md")


def test_missing_linked_file(tmp_path):
    problems = _mutate(
        tmp_path,
        ("(contract-checklist.md) § Tests", "(gone.md) § Tests"),
        name="references/design-workflow.md",
    )
    _assert_only(problems, "citation", "gone.md", "does not exist")


def test_link_in_an_earlier_section_is_not_a_fallback(tmp_path):
    bare = "The schema and fingerprint endpoints"
    problems = _mutate(
        tmp_path, (bare, f"### Later\n\n{bare}"), name="references/design-workflow.md"
    )
    _assert_only(problems, "citation", "§ Machine Schema", "no such heading in design-workflow.md")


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
def test_section_heading_missing(tmp_path, number):
    problems = _mutate(tmp_path, (f"\n## {number}. ", "\n## "))
    _assert_only(problems, "precondition", f"§{number}", "0 headings")


@pytest.mark.parametrize("number", [1, 2, 3, 4])
def test_section_heading_duplicated(tmp_path, number):
    problems = _mutate(tmp_path, ("\n## 5. ", f"\n## {number}. Again\n\n## 5. "))
    _assert_only(problems, "precondition", f"§{number}", "2 headings")


@pytest.mark.parametrize(("number", "following"), [(1, "\n## 2. "), (2, "\n## 3. ")])
def test_section_with_two_json_fences(tmp_path, number, following):
    problems = _mutate(tmp_path, (following, f"\n```json\n{{}}\n```\n{following}"))
    _assert_only(problems, "precondition", f"§{number}", "2 json fences")


@pytest.mark.parametrize(("number", "last"), [(1, False), (2, True)])
def test_section_without_a_json_fence(tmp_path, number, last):
    opening = '```json\n{\n  "schema_version"'
    problems = _mutate(tmp_path, (opening, opening.replace("json", "text")), last=last)
    _assert_only(problems, "precondition", f"§{number}", "0 json fences")


def test_unparseable_fence(tmp_path):
    problems = _mutate(tmp_path, ('"schema_version": "1.0",', '"schema_version": "1.0",,'))
    _assert_only(problems, "precondition", "does not parse")


@pytest.mark.parametrize("key", ["commands", "global_flags", "symbolic_error_codes", "exit_codes"])
def test_schema_key_missing(tmp_path, key):
    _assert_only(_mutate(tmp_path, (f'  "{key}": ', '  "renamed": ')), "precondition", key)


@pytest.mark.parametrize("key", ["commands", "global_flags", "symbolic_error_codes", "exit_codes"])
def test_schema_key_empty(tmp_path, key):
    problems = _mutate(tmp_path, (f'  "{key}": ', f'  "{key}": [], "renamed": '))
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
def test_schema_key_of_the_wrong_type(tmp_path, key, value):
    problems = _mutate(tmp_path, (f'  "{key}": ', f'  "{key}": {value}, "renamed": '))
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
def test_fence_info_string_carries_more_than_the_language(tmp_path, number, language, rest, last):
    """check_fences.py skips such a fence, so nothing would reject a NaN in it."""
    info = f"{language} title=x"
    edit = (f"```{language}\n{rest}", f"```{info}\n{rest}")
    problems = _mutate(tmp_path, edit, last=last)
    _assert_only(problems, "precondition", f"§{number}", repr(info), f"expected {language!r}")
    assert len(problems) == 1


@pytest.mark.parametrize("info", ["jsonc", "", "json title=x", "JSON"])
def test_section_4_fence_not_tagged_json(tmp_path, info):
    """Such a fence could hide an unknown code from the error-object check."""
    old = '```json\n{\n  "code": "VALIDATION_ERROR"'
    problems = _mutate(tmp_path, (old, f'```{info}\n{{\n  "code": "NOPE"'))
    _assert_only(problems, "precondition", "§4", repr(info), "expected 'json'")
    assert len(problems) == 1


@pytest.mark.parametrize("info", ["jsonc", "", "text"])
@pytest.mark.parametrize(
    "body",
    ['{"error":{"code":"NOPE","message":"x"}}', '[\n  {"error": {"code": "NOPE"}}\n]'],
    ids=["object", "array"],
)
def test_section_3_payload_not_tagged_json(tmp_path, info, body):
    """Such a fence would be skipped, and so hide an unknown code."""
    problems = _mutate(tmp_path, ("## 4. ", f"```{info}\n{body}\n```\n\n## 4. "))
    _assert_only(problems, "precondition", "§3", repr(info), "expected 'json' or 'ndjson'")
    assert len(problems) == 1


def test_no_error_object_in_section_4(tmp_path):
    skill = _copy(tmp_path)
    path = skill / EXAMPLES
    head, heading, tail = path.read_text().partition("\n## 4. ")
    assert heading
    path.write_text(head + heading + re.sub(r"(?s)```json\n.*?\n```\n", "", tail))
    _assert_only(_check(skill), "precondition", "§4", "error object")


def test_no_nested_error_in_section_3(tmp_path):
    problems = _mutate(tmp_path, ('"id":"wgt_999","error":{', '"id":"wgt_999","problem":{'))
    _assert_only(problems, "precondition", "§3", "nested error")


def test_missing_examples_file(tmp_path):
    skill = _copy(tmp_path)
    (skill / EXAMPLES).unlink()
    assert any("examples.md:1: precondition: " in problem for problem in _check(skill))


def test_main_exit_codes(tmp_path, capsys):
    assert _module().main([str(SKILL)]) == 0
    skill = _copy(tmp_path)
    _edit(skill, EXAMPLES, (GET_LEAF, ""))
    assert _module().main([str(skill)]) == 1
    assert "command-inventory" in capsys.readouterr().out
    assert _module().main([]) not in (0, 1)
