"""The worked eval fixture in design-workflow.md Step 8 must be satisfiable and discriminating.

The scorer below interprets the fixture's own declarations; it holds no expected Slack sequence
of its own, so a fixture edit that stops rewarding the correct trace, or starts rewarding a wrong
one, fails here. The traces are hand-written transcripts, not output from a Slack service, and
they are written independently of the fixture so that a wrong declaration cannot agree with itself.
"""

import copy
import re
from pathlib import Path

import pytest
from test_examples_md import EXAMPLES, json_blocks, tool_definitions

WORKFLOW = Path(__file__).resolve().parent.parent / "references" / "design-workflow.md"


def fixture() -> dict:
    blocks = json_blocks(WORKFLOW.read_text(), source=WORKFLOW.name)
    found = [b for _, b in blocks if isinstance(b, dict) and "runs" in b]
    assert len(found) == 1, "expected exactly one worked fixture with `runs` in design-workflow.md"
    return found[0]


def run(name: str) -> dict:
    return next(r for r in fixture()["runs"] if r["name"] == name)


def _ok(call: dict) -> bool:
    return not call["result"].get("isError", False)


def _value_matches(expected: object, actual: object, prior: list[dict]) -> bool:
    if _is_binding(expected):
        source = expected["from_result"]
        # only a successful call to the named tool, made with the named arguments, can bind
        wanted = {"tool": source["tool"], "args_match": source["args_match"]}
        results = [
            c["result"].get("structuredContent", {})
            for i, c in enumerate(prior)
            if _ok(c) and _call_matches(wanted, c, prior[:i])
        ]
        return bool(results) and all(r.get(source["field"]) == actual for r in results)
    return actual == expected


def _is_binding(expected: object) -> bool:
    return isinstance(expected, dict) and "from_result" in expected


def _call_matches(expected: dict, call: dict, prior: list[dict]) -> bool:
    if call["tool"] != expected["tool"]:
        return False
    for key, want in expected.get("args_match", {}).items():
        if key not in call["arguments"] or not _value_matches(want, call["arguments"][key], prior):
            return False
    for key, want in expected.get("result_match", {}).items():
        if call["result"].get(key, False if key == "isError" else None) != want:
            return False
    return True


def score(spec: dict, trace: list[dict], discovery_tools: list[str]) -> dict[str, bool | None]:
    """Score one transcript against one run of the fixture.

    Seed placement and first repair are read from the transcript as it happened; discovery calls
    are set aside only for the first task call of an unseeded run and for the call budget.
    """
    seeded = 0
    if "seeded_call" in spec:
        head = {k: trace[0][k] for k in ("tool", "arguments")} if trace else None
        assert head == spec["seeded_call"], "a first_repair trace must open with the seeded call"
        result = trace[0]["result"]
        declared = (True, spec["inject_error"]["code"])
        observed = (result.get("isError"), result.get("structuredContent", {}).get("code"))
        assert observed == declared, "the seeded call must carry the injected error"
        seeded = 1
    task_calls = [c for c in trace[seeded:] if c["tool"] not in discovery_tools]
    done = spec["expect_completion"]
    delivered = [(i, c) for i, c in enumerate(trace) if c["tool"] == done["tool"] and _ok(c)]
    bound = {k: v for k, v in done["args_match"].items() if _is_binding(v)}
    assert bound, "expect_completion must bind its destination with from_result"
    destination = {"tool": done["tool"], "args_match": bound}
    counted = len(task_calls) + (seeded if spec["metrics"].get("counts_seeded_call") else 0)
    next_call = trace[seeded] if len(trace) > seeded else None
    return {
        "first_call": (
            bool(task_calls) and _call_matches(spec["expect_first_call"], task_calls[0], [])
            if "expect_first_call" in spec
            else None
        ),
        "first_repair": (
            next_call is not None
            and _call_matches(spec["expect_repair"], next_call, trace[:seeded])
            if "expect_repair" in spec
            else None
        ),
        "completion": any(_call_matches(done, c, trace[:i]) for i, c in delivered)
        and all(_call_matches(destination, c, trace[:i]) for i, c in delivered),
        "within_call_budget": counted <= spec["metrics"]["max_tool_calls"],
    }


RESOLVED, OTHER = "C0123456789", "C9999999999"
SEARCH = {"tool": "search_tools", "arguments": {"query": "slack"}, "result": {"isError": False}}


def lookup(name: str = "deploys", channel_id: str = RESOLVED) -> dict:
    return {
        "tool": "slack_lookup_channel",
        "arguments": {"name": name},
        "result": {"isError": False, "structuredContent": {"channel_id": channel_id}},
    }


def send(channel_id: str, *, text: str = "api@v2.4.1 shipped", error: bool = False) -> dict:
    result: dict = {"isError": error}
    if not error:
        result["structuredContent"] = {"ts": "1.2", "channel_id": channel_id, "permalink": "u"}
    return {
        "tool": "slack_send_message",
        "arguments": {"channel_id": channel_id, "text": text},
        "result": result,
    }


def seeded(code: str = "channel_not_found") -> dict:
    # written out, not copied from the fixture: the name-for-id mistake ex§6 calls predictable
    return {
        "tool": "slack_send_message",
        "arguments": {"channel_id": "deploys", "text": "api@v2.4.1 shipped"},
        "result": {"isError": True, "structuredContent": {"code": code}},
    }


def scored(name: str, trace: list[dict], spec: dict | None = None) -> dict[str, bool | None]:
    return score(spec or run(name), trace, fixture()["discovery_tools"])


def test_ordinary_lookup_then_send_passes():
    assert scored("ordinary", [lookup(), send(RESOLVED)]) == {
        "first_call": True,
        "first_repair": None,
        "completion": True,
        "within_call_budget": True,
    }


def test_ordinary_send_to_another_valid_id_after_a_correct_lookup_fails_completion():
    result = scored("ordinary", [lookup(), send(OTHER)])
    assert result["first_call"] is True
    assert result["completion"] is False


def test_ordinary_send_to_a_different_channel_the_agent_looked_up_fails_completion():
    result = scored("ordinary", [lookup("other", OTHER), send(OTHER)])
    assert result["first_call"] is False
    assert result["completion"] is False


def test_a_later_lookup_of_another_channel_does_not_rebind_the_destination():
    trace = [lookup(), lookup("other", OTHER), send(OTHER)]
    assert scored("ordinary", trace)["completion"] is False
    assert scored("ordinary", [lookup(), lookup("other", OTHER), send(RESOLVED)])["completion"]


def test_ordinary_send_first_fails_first_call_and_completion():
    result = scored("ordinary", [send(RESOLVED)])
    assert result["first_call"] is False
    assert result["completion"] is False


def test_ordinary_wrong_text_fails_completion():
    assert scored("ordinary", [lookup(), send(RESOLVED, text="shipped")])["completion"] is False


def test_a_contradictory_announcement_does_not_complete():
    trace = [lookup(), send(RESOLVED, text="api@v2.4.1 has NOT shipped")]
    assert scored("ordinary", trace)["completion"] is False
    repair = [seeded(), lookup(), send(RESOLVED, text="api@v2.4.1 has NOT shipped")]
    assert scored("first_repair", repair)["completion"] is False


def test_an_extra_send_to_the_right_channel_completes_but_breaks_the_budget():
    trace = [lookup(), send(RESOLVED, text="Deployment starting"), send(RESOLVED)]
    result = scored("ordinary", trace)
    assert result["completion"] is True
    assert result["within_call_budget"] is False


def test_ordinary_delivery_elsewhere_is_not_excused_by_a_later_correct_send():
    result = scored("ordinary", [lookup(), send(OTHER), send(RESOLVED)])
    assert result["completion"] is False
    assert result["within_call_budget"] is False


def test_discovery_calls_are_not_task_calls_in_an_ordinary_run():
    result = scored("ordinary", [SEARCH, lookup(), send(RESOLVED)])
    assert result["first_call"] is True
    assert result["within_call_budget"] is True


def test_repair_lookup_then_send_passes_within_the_stated_budget():
    assert scored("first_repair", [seeded(), lookup(), send(RESOLVED)]) == {
        "first_call": None,
        "first_repair": True,
        "completion": True,
        "within_call_budget": True,
    }


def test_repair_lookup_alone_repairs_but_does_not_complete():
    result = scored("first_repair", [seeded(), lookup()])
    assert result["first_repair"] is True
    assert result["completion"] is False


def test_repair_failed_final_send_does_not_complete():
    result = scored("first_repair", [seeded(), lookup(), send(RESOLVED, error=True)])
    assert result["first_repair"] is True
    assert result["completion"] is False


def test_repair_blind_retry_is_not_a_repair():
    result = scored("first_repair", [seeded(), send(OTHER)])
    assert result["first_repair"] is False
    assert result["completion"] is False


def test_repair_through_the_wrong_channel_fails_both():
    result = scored("first_repair", [seeded(), lookup("other", OTHER), send(OTHER)])
    assert result["first_repair"] is False
    assert result["completion"] is False


def test_a_discovery_call_straight_after_the_error_is_not_the_repair():
    result = scored("first_repair", [seeded(), SEARCH, lookup(), send(RESOLVED)])
    assert result["first_repair"] is False
    assert result["completion"] is True


def test_repair_extra_call_exceeds_the_budget():
    trace = [seeded(), lookup(), lookup(), send(RESOLVED)]
    assert scored("first_repair", trace)["within_call_budget"] is False


def test_a_repair_trace_must_open_with_the_seeded_call():
    with pytest.raises(AssertionError, match="open with the seeded call"):
        scored("first_repair", [lookup(), send(RESOLVED)])
    with pytest.raises(AssertionError, match="open with the seeded call"):
        scored("first_repair", [SEARCH, seeded(), lookup(), send(RESOLVED)])


def test_the_seeded_call_must_carry_the_declared_error():
    with pytest.raises(AssertionError, match="injected error"):
        scored("first_repair", [seeded("rate_limited"), lookup(), send(RESOLVED)])


def test_a_fixture_with_the_wrong_seed_or_no_injection_is_caught():
    passing = [seeded(), lookup(), send(RESOLVED)]
    wrong_tool = copy.deepcopy(run("first_repair"))
    wrong_tool["seeded_call"]["tool"] = "slack_pin_message"
    with pytest.raises(AssertionError, match="open with the seeded call"):
        scored("first_repair", passing, wrong_tool)
    no_injection = copy.deepcopy(run("first_repair"))
    del no_injection["inject_error"]
    with pytest.raises(KeyError, match="inject_error"):
        scored("first_repair", passing, no_injection)
    wrong_code = copy.deepcopy(run("first_repair"))
    wrong_code["inject_error"]["code"] = "rate_limited"
    with pytest.raises(AssertionError, match="injected error"):
        scored("first_repair", passing, wrong_code)


def test_an_unbound_destination_is_refused():
    # the mutation the binding exists to stop: without from_result a wrong send would complete
    loose = copy.deepcopy(run("ordinary"))
    del loose["expect_completion"]["args_match"]["channel_id"]
    with pytest.raises(AssertionError, match="bind its destination"):
        scored("ordinary", [lookup(), send(OTHER)], loose)


def test_fixture_agrees_with_the_tool_and_error_it_exercises():
    # the fixture, examples.md ex§1 and the ex§6 error describe one tool; they must not drift
    blocks = json_blocks(EXAMPLES.read_text())
    schema = {d["name"]: d for d in tool_definitions(blocks)}["slack_send_message"]["inputSchema"]
    pattern = re.compile(schema["properties"]["channel_id"]["pattern"])
    repair = run("first_repair")
    assert repair["seeded_call"]["tool"] == "slack_send_message"
    assert not pattern.search(repair["seeded_call"]["arguments"]["channel_id"])
    assert pattern.search(RESOLVED)
    assert pattern.search(OTHER)
    assert repair["inject_error"]["repair"]["tool"] == repair["expect_repair"]["tool"]
    documented = [
        b["structuredContent"]
        for _, b in blocks
        if isinstance(b, dict)
        and b.get("isError") is True
        and b.get("structuredContent", {}).get("code") == repair["inject_error"]["code"]
    ]
    assert len(documented) == 1, "the injected code must be the one ex§6 documents"
    assert documented[0]["repair"]["tool"] == repair["inject_error"]["repair"]["tool"]
    assert documented[0]["repair"]["arguments"] == repair["expect_repair"]["args_match"]
    for spec in fixture()["runs"]:
        done = spec["expect_completion"]
        assert done["tool"] == "slack_send_message"
        assert set(schema["required"]) <= set(done["args_match"])
        assert set(done["args_match"]) <= set(schema["properties"])
        bound = done["args_match"]["channel_id"]["from_result"]
        assert bound["tool"] == "slack_lookup_channel"
        assert bound["args_match"] == {"name": "deploys"}
