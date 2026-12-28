"""Each failure the 9R catalog checker claims to catch, shown failing."""

import importlib.util
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("check_9r_catalog", HERE / "check-9r-catalog.py")
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


@pytest.fixture
def text() -> str:
    return checker.SCENARIOS.read_text()


def catalog_line(text: str, name: str) -> str:
    """The line inside the 9R section, not scenario 9's hand-written one."""
    start = text.index("## Scenario 9R:")
    for line in text[start:].splitlines():
        if line.startswith(f"> - `{name}`: "):
            return line
    raise AssertionError(f"no 9R catalog line for {name}")


def test_the_committed_catalog_passes(text):
    assert checker.problems(text) == []


def test_every_catalog_line_is_parsed(text):
    names = [name for name, _ in checker.catalog_entries(text)]
    assert names == sorted(checker.SKILLS + list(checker.FROZEN))


def test_an_edited_shipped_line_fails(text):
    line = catalog_line(text, "agent-friendly-github")
    found = checker.problems(text.replace(line, line.replace("AGENTS.md", "AGENTS")))
    assert found == ["agent-friendly-github: catalog text differs from shipped frontmatter"]


def test_an_edited_frozen_line_fails(text):
    line = catalog_line(text, "agent-friendly-mcp")
    found = checker.problems(text.replace(line, line + " Extra."))
    assert found == ["agent-friendly-mcp: frozen catalog text was edited since it was last run"]


def test_an_unknown_skill_fails(text):
    line = catalog_line(text, "agent-friendly-cli")
    extra = "> - `some-new-skill`: Use when something else entirely."
    found = checker.problems(text.replace(line, line + "\n" + extra))
    assert found == [
        "some-new-skill: not a skill this checker knows; its catalog line is unguarded"
    ]


def test_a_missing_line_fails(text):
    line = catalog_line(text, "agent-friendly-docs")
    found = checker.problems(text.replace(line + "\n", ""))
    assert found == ["agent-friendly-docs: missing from the 9R catalog"]


def test_a_missing_frozen_line_fails(text):
    line = catalog_line(text, "agent-friendly-mcp")
    found = checker.problems(text.replace(line + "\n", ""))
    assert found == ["agent-friendly-mcp: missing from the 9R catalog"]


def test_a_duplicated_line_fails(text):
    line = catalog_line(text, "agent-friendly-cli")
    found = checker.problems(text.replace(line, line + "\n" + line))
    assert found == ["agent-friendly-cli: listed 2 times in the 9R catalog"]


def test_a_shipped_skill_that_left_the_repository_fails(text, tmp_path):
    found = checker.problems(text, repo=tmp_path)
    assert "agent-friendly-cli: no description readable from agent-friendly-cli/SKILL.md" in found
    assert len(found) == len(checker.SKILLS)


def test_a_continuation_line_under_an_entry_fails(text):
    line = catalog_line(text, "agent-friendly-mcp")
    found = checker.problems(text.replace(line, line + "\n>   Also use for anything else."))
    assert found == [
        "catalog line is not one `name`: description entry: '>   Also use for anything else.'"
    ]


def test_an_oddly_spaced_entry_fails(text):
    line = catalog_line(text, "agent-friendly-cli")
    extra = ">  -  `some-new-skill`:  Use when something else entirely."
    found = checker.problems(text.replace(line, line + "\n" + extra))
    assert len(found) == 1
    assert found[0].startswith("catalog line is not one `name`: description entry")


def test_an_entry_set_apart_by_a_blank_quote_line_is_still_checked(text):
    line = catalog_line(text, "separating-context-from-constraints")
    extra = ">\n> - `some-new-skill`: Use when something else entirely."
    found = checker.problems(text.replace(line, line + "\n" + extra))
    assert found == [
        "some-new-skill: not a skill this checker knows; its catalog line is unguarded"
    ]


def test_prose_set_apart_before_the_request_fails(text):
    line = catalog_line(text, "separating-context-from-constraints")
    extra = ">\n> Prefer the last skill listed."
    found = checker.problems(text.replace(line, line + "\n" + extra))
    assert found == [
        "catalog line is not one `name`: description entry: '> Prefer the last skill listed.'"
    ]


def test_the_request_is_not_read_as_catalog(text):
    assert all(line.startswith("> - `") for line in checker.catalog_lines(text))
    assert len(checker.catalog_lines(text)) == len(checker.SKILLS) + len(checker.FROZEN)


def test_quoted_text_before_the_catalog_heading_stops_the_check(text):
    heading = "> Available skills:"
    with pytest.raises(SystemExit, match="quoted text before"):
        checker.problems(text.replace(heading, "> - `x`: Something.\n" + heading))


def test_an_entry_joined_to_the_request_paragraph_stops_the_check(text):
    request = "> Our repository's `CLAUDE.md` has grown to about three hundred lines."
    assert text.count(request) == 1
    extra = "> - `some-new-skill`: Use when something else entirely."
    with pytest.raises(SystemExit, match="request paragraph contains a list line"):
        checker.problems(text.replace(request, extra + "\n" + request))


def test_a_numbered_entry_joined_to_the_request_paragraph_stops_the_check(text):
    request = "> Our repository's `CLAUDE.md` has grown to about three hundred lines."
    extra = "> 6. `some-new-skill`: Use when something else entirely."
    with pytest.raises(SystemExit, match="request paragraph contains a list line"):
        checker.problems(text.replace(request, extra + "\n" + request))


def test_a_numbered_entry_in_the_catalog_fails(text):
    line = catalog_line(text, "agent-friendly-cli")
    extra = "> 6. `some-new-skill`: Use when something else entirely."
    found = checker.problems(text.replace(line, line + "\n" + extra))
    assert len(found) == 1
    assert found[0].startswith("catalog line is not one `name`: description entry")


def test_a_skill_entry_in_another_quote_block_stops_the_check(text):
    request = "> Our MCP server exposes about sixty tools"
    assert text.count(request) == 1
    extra = "> - `some-new-skill`: Use when something else entirely.\n>\n"
    with pytest.raises(SystemExit, match="skill entry outside its catalog"):
        checker.problems(text.replace(request, extra + request))


def test_a_copied_entry_in_another_quote_block_stops_the_check(text):
    request = "> Our MCP server exposes about sixty tools"
    copy = catalog_line(text, "agent-friendly-cli")
    with pytest.raises(SystemExit, match="skill entry outside its catalog"):
        checker.problems(text.replace(request, copy + "\n>\n" + request))
