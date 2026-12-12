"""The focused route in SKILL.md walks cited rule ids, so a dependency must be one.

A rule that names another section only as a bare `§N` contributes no edge: a
focused read seeded with §3 once closed over 49 rules without leaving §1 and §3,
although several of those rules lean on §6. These tests pin the edges that fix
restored and stop a new bare cross-section reference from arriving unreviewed.
They do not pin the closure's size, which moves whenever a rule is added.
"""

from __future__ import annotations

import re

import check_rule_ids as c

TEXT = c.CHECKLIST.read_text(encoding="utf-8")
EDGES = c.dependency_edges(TEXT)

# Bare `§N` references to another section that are orientation or rationale, not
# a rule the reader needs in order to apply this one, as (rule, section named).
# Adding a pair is a decision: if the reference names a rule the reader must
# apply, cite its id instead.
ORIENTATION_ONLY = {
    ("1.metadata-contract", "9"),
    ("2.surface-is-contract", "9"),
    ("3.structured-default", "6"),
    ("3.structured-default", "8"),
    ("3.patch-ops", "8"),
    ("7.task-fallback", "3"),
    ("9.fingerprint-coverage", "3"),
    ("9.deprecated-discoverable", "2"),
    ("9.tier-metadata", "2"),
}


def bare_cross_section_refs(text: str) -> set[tuple[str, str]]:
    """(rule, section) for every bare `§N` in a rule body that names another checklist section."""
    found: set[tuple[str, str]] = set()
    stack: list[tuple[int, str]] = []
    lines = text.split("\n")
    for line, in_fence in zip(lines, c._strip_fenced(lines), strict=True):
        if in_fence or not line.strip():
            continue
        if line.startswith("#"):
            stack.clear()
            continue
        indent = len(line) - len(line.lstrip())
        while stack and stack[-1][0] >= indent:
            stack.pop()
        if m := c.RULE_RE.match(line):
            stack.append((indent, m.group("id")))
        if not stack:
            continue
        owner = stack[-1][1]
        # ex§N numbers an example section, not a checklist section
        prose = re.sub(r"ex§\d+[a-z]?", "", line)
        sections = {s for pair in re.findall(r"§(\d)(?:/§?(\d))?", prose) for s in pair if s}
        found |= {(owner, s) for s in sections - {owner.split(".")[0]}}
    return found


def test_every_edge_target_is_a_declared_rule():
    declared, problems = c.declared_ids(TEXT)
    assert problems == []
    assert set(EDGES) == set(declared)
    assert {t for targets in EDGES.values() for t in targets} <= set(declared)


def test_operational_dependencies_are_direct_edges():
    expected = {
        ("3.dispatched-vs-applied", "6.repair-object"),
        ("3.dispatched-vs-applied", "6.repair-callable"),
        ("6.repair-object", "6.repair-callable"),
        ("3.stringified-shim", "6.field-feedback"),
        ("3.failure-contract", "6.tool-errors"),
        ("3.declare-params", "1.implicit-state"),
        ("1.state-handles", "3.sec-handle-modes"),
        ("7.task-handles", "1.state-handles"),
        ("8.cursor-lifetime", "3.sec-handle-modes"),
        ("4.jsonrpc-errors", "6.resource-errors"),
        ("4.token-rules", "8.truncation"),
        ("4.failure-contract", "6.one-envelope"),
        ("7.failed-task", "6.one-envelope"),
        ("3.output-schema-scope", "6.one-envelope"),
        ("6.one-envelope", "6.repair-object"),
        ("2.pagination", "8.cursor-lifetime"),
        ("2.token-rules", "8.filters"),
    }
    missing = {(a, b) for a, b in expected if b not in EDGES[a]}
    assert missing == set()


def test_a_nested_rule_is_reachable_from_its_parent():
    assert {"2.pd-host", "2.pd-server", "2.pd-reduction"} <= EDGES["2.progressive-disclosure"]


def test_a_section_three_read_reaches_the_repair_contract():
    seed = {r for r in EDGES if r.startswith("3.")} | {"1.spec-revision"}
    closure = c.citation_closure(EDGES, seed)
    assert {"6.repair-object", "6.repair-callable", "6.field-feedback"} <= closure


def test_closure_terminates_on_a_cycle():
    # the success-side follow_up and the error-side repair cite each other
    assert "6.repair-object" in EDGES["3.dispatched-vs-applied"]
    assert "3.dispatched-vs-applied" in EDGES["6.repair-object"]
    closure = c.citation_closure(EDGES, {"3.dispatched-vs-applied"})
    assert {"3.dispatched-vs-applied", "6.repair-object"} <= closure


def test_no_unreviewed_bare_cross_section_reference():
    assert bare_cross_section_refs(TEXT) - ORIENTATION_ONLY == set()
    # the list stays honest: a pair whose bare reference is gone must be dropped
    assert ORIENTATION_ONLY - bare_cross_section_refs(TEXT) == set()


def test_the_bare_reference_instrument_fires_on_a_known_positive():
    text = "## 3. Tools\n\n- `[3.x]` **Lead.** Follows the §6 repair rule.\n"
    assert bare_cross_section_refs(text) == {("3.x", "6")}
    same = "## 3. Tools\n\n- `[3.x]` **Lead.** See §3 and `examples.md` ex§6 and ex§6.\n"
    assert bare_cross_section_refs(same) == set()
    # a second section named by an already-listed rule is a new pair, not a free ride
    more = "## 3. Tools\n\n- `[3.x]` **Lead.** The §6 rule.\n  And now the §7 rule too.\n"
    assert bare_cross_section_refs(more) == {("3.x", "6"), ("3.x", "7")}


def test_a_whole_section_seed_stays_under_the_escalation_bound():
    # SKILL.md's focused route escalates past half the rules and says one section never gets there
    edges = c.dependency_edges(TEXT)
    sizes = {}
    for section in "123456789":
        seed = {rule for rule in edges if rule.startswith(f"{section}.")} | {"1.spec-revision"}
        assert len(seed) > 1
        sizes[section] = len(c.citation_closure(edges, seed))
    assert max(sizes.values()) * 2 <= len(edges), sizes
    # known positive: seeding every section reads everything, which is past the bound
    assert len(c.citation_closure(edges, set(edges))) * 2 > len(edges)


# a bare §N straight after the file name, or carried on from an ex§N earlier in the same list
EXAMPLES_BARE = re.compile(
    r"examples\.md(?:`|\]\([^)]*\))? §\d"
    r"|ex§\d+[a-z]?(?: \([^)]*\))?(?:,| and| or|/) ?§\d"
)


def test_example_sections_are_written_ex_section_everywhere():
    # SKILL.md's notation rule: a bare §N is a checklist section, ex§N an examples.md section
    references = c.CHECKLIST.parent
    files = [references.parent / "SKILL.md", *sorted(references.glob("*.md"))]
    assert c.CHECKLIST in files
    hits = [
        f"{path.name}:{number}"
        for path in files
        for number, line in enumerate(path.read_text().splitlines(), 1)
        if EXAMPLES_BARE.search(line)
    ]
    assert hits == []


def test_the_example_notation_instrument_fires_on_known_positives():
    assert EXAMPLES_BARE.search("See `examples.md` §9 for it.")
    assert EXAMPLES_BARE.search("See [examples.md](references/examples.md) §9.")
    # a list whose first entry was converted must not hide the rest
    assert EXAMPLES_BARE.search("*Worked shapes: `examples.md` ex§1 (tool schema), §2 (response).*")
    assert EXAMPLES_BARE.search("`examples.md` ex§1 (a), ex§2 (b), §2a (c).")
    assert EXAMPLES_BARE.search("See ex§1/§4 and ex§5 or §6.")
    assert not EXAMPLES_BARE.search("See `examples.md` ex§9 for it.")
    assert not EXAMPLES_BARE.search("*(maps to §6; see `examples.md` ex§6 for the shape)*")
    assert not EXAMPLES_BARE.search("See ex§1/ex§4/ex§5 and ex§7, ex§8.")


def test_edges_ignore_fences_and_text_outside_rules():
    text = (
        "## 3. Tools\n\n"
        "- `[3.a]` **Lead.** Cites `[6.b]`.\n"
        "  - `[3.child]` **Nested.** Cites `[6.c]`.\n"
        "  Back in the parent, citing `[6.d]`.\n"
        "```\n`[6.fenced]`\n```\n"
        "\nProse outside any rule cites `[6.e]`.\n"
    )
    assert c.dependency_edges(text) == {"3.a": {"6.b", "3.child", "6.d"}, "3.child": {"6.c"}}
