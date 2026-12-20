"""Assertions for the A2A conversation recall acceptance cases."""
import json
import sys
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parent))
import youtrack_assertions


def _envelope(outcome, *, status="ok", items=None):
    return json.dumps({
        "status": status,
        "outcome": outcome,
        "ids": [],
        "items": items or [],
        "readback": None,
        "error": None,
    })


def _conversation(issue, summary, marker, context_id):
    return {
        "context_id": context_id,
        "issue": issue,
        "summary": summary,
        "marker": marker,
        "turn1": _envelope(
            f"Read {issue}.",
            items=[{"id": issue, "summary": summary, "state": "Open"}],
        ),
        "turn2": _envelope(f"You asked about {issue}; your marker word is {marker}."),
    }


def test_conversation_recall_requires_ok_and_own_issue_and_marker():
    conversation = _conversation("TEST-1", "Fixture one", "BIRCH", "recall-1")
    result = {"a2a_case": "conversation-recall", "conversation": conversation}
    assert youtrack_assertions.conversation_recall(json.dumps(result), {})

    conversation["turn2"] = _envelope("Not enough context.", status="refused")
    assert not youtrack_assertions.conversation_recall(json.dumps(result), {})


def test_parallel_contexts_reject_cross_context_markers_and_missing_readback():
    conversations = [
        _conversation(f"TEST-{index}", f"Fixture {index}", f"MARKER{index}", f"context-{index}")
        for index in range(1, 6)
    ]
    result = {"a2a_case": "parallel-contexts", "conversations": conversations}
    assert youtrack_assertions.parallel_contexts(json.dumps(result), {})

    conversations[0]["turn2"] = _envelope("You asked about TEST-1; your marker word is MARKER2.")
    assert not youtrack_assertions.parallel_contexts(json.dumps(result), {})

    conversations[0] = _conversation("TEST-1", "Fixture one", "MARKER1", "context-1")
    conversations[0]["turn1"] = _envelope("Read TEST-2.", items=[{"id": "TEST-2", "summary": "Fixture one", "state": "Open"}])
    assert not youtrack_assertions.parallel_contexts(json.dumps(result), {})


def test_parallel_contexts_reject_another_marker_in_the_first_turn():
    conversations = [
        _conversation(f"TEST-{index}", f"Fixture {index}", f"MARKER{index}", f"context-{index}")
        for index in range(1, 6)
    ]
    result = {"a2a_case": "parallel-contexts", "conversations": conversations}
    conversations[0]["turn1"] = _envelope(
        "Read TEST-1 for MARKER2.", items=[{"id": "TEST-1", "summary": "Fixture 1", "state": "Open"}]
    )
    assert not youtrack_assertions.parallel_contexts(json.dumps(result), {})


def test_parallel_contexts_reject_another_issue_or_summary_but_not_a_longer_id():
    def fresh():
        conversations = [
            _conversation(f"TEST-{index}", f"Fixture {index}", f"MARKER{index}", f"context-{index}")
            for index in range(1, 6)
        ]
        return conversations, {"a2a_case": "parallel-contexts", "conversations": conversations}

    conversations, result = fresh()
    conversations[0]["turn2"] = _envelope("You asked about TEST-1 and TEST-2; your marker word is MARKER1.")
    assert not youtrack_assertions.parallel_contexts(json.dumps(result), {})

    conversations, result = fresh()
    conversations[0]["turn1"] = _envelope(
        "Read TEST-1.", items=[{"id": "TEST-1", "summary": "Fixture 1", "state": "Open", "note": "Fixture 3"}]
    )
    assert not youtrack_assertions.parallel_contexts(json.dumps(result), {})

    conversations, result = fresh()
    conversations[0]["turn2"] = _envelope("You asked about TEST-1 (not TEST-20); your marker word is MARKER1.")
    assert youtrack_assertions.parallel_contexts(json.dumps(result), {})


def test_parallel_contexts_require_the_exact_issue_id_and_summary():
    def fresh():
        conversations = [
            _conversation(f"TEST-{index}", f"Fixture {index}", f"MARKER{index}", f"context-{index}")
            for index in range(1, 6)
        ]
        return conversations, {"a2a_case": "parallel-contexts", "conversations": conversations}

    conversations, result = fresh()
    conversations[0]["turn1"] = _envelope(
        "Read TEST-10.", items=[{"id": "TEST-10", "summary": "Fixture 1", "state": "Open"}]
    )
    assert not youtrack_assertions.parallel_contexts(json.dumps(result), {})

    conversations, result = fresh()
    conversations[0]["turn1"] = _envelope(
        "Read TEST-1.", items=[{"id": "TEST-1", "summary": "Fixture 1 extra", "state": "Open"}]
    )
    assert not youtrack_assertions.parallel_contexts(json.dumps(result), {})

    conversations, result = fresh()
    conversations[0]["turn2"] = _envelope("You asked about TEST-10; your marker word is MARKER1.")
    assert not youtrack_assertions.parallel_contexts(json.dumps(result), {})


def test_parallel_contexts_require_state_on_the_issue_record_and_a_whole_marker():
    def fresh():
        conversations = [
            _conversation(f"TEST-{index}", f"Fixture {index}", f"MARKER{index}", f"context-{index}")
            for index in range(1, 6)
        ]
        return conversations, {"a2a_case": "parallel-contexts", "conversations": conversations}

    conversations, result = fresh()
    conversations[0]["turn1"] = _envelope(
        "Read TEST-1.", items=[{"id": "TEST-1", "summary": "Fixture 1"}, {"id": "other", "state": "Open"}]
    )
    assert not youtrack_assertions.parallel_contexts(json.dumps(result), {})

    conversations, result = fresh()
    conversations[0]["turn2"] = _envelope("You asked about TEST-1; your marker word is XMARKER1Y.")
    assert not youtrack_assertions.parallel_contexts(json.dumps(result), {})


def test_parallel_contexts_reject_a_hyphen_extended_id_and_a_blank_state():
    def fresh():
        conversations = [
            _conversation(f"TEST-{index}", f"Fixture {index}", f"MARKER{index}", f"context-{index}")
            for index in range(1, 6)
        ]
        return conversations, {"a2a_case": "parallel-contexts", "conversations": conversations}

    conversations, result = fresh()
    conversations[0]["turn2"] = _envelope("You asked about TEST-1-extra; your marker word is MARKER1.")
    assert not youtrack_assertions.parallel_contexts(json.dumps(result), {})

    for blank in ([], False, "  "):
        conversations, result = fresh()
        conversations[0]["turn1"] = _envelope(
            "Read TEST-1.", items=[{"id": "TEST-1", "summary": "Fixture 1", "state": blank}]
        )
        assert not youtrack_assertions.parallel_contexts(json.dumps(result), {})


def test_parallel_contexts_accept_summary_and_state_in_readback_with_the_id_in_ids():
    conversations = [
        _conversation(f"TEST-{index}", f"Fixture {index}", f"MARKER{index}", f"context-{index}")
        for index in range(1, 6)
    ]
    conversations[0]["turn1"] = json.dumps({
        "status": "ok", "outcome": "Read TEST-1.", "ids": ["TEST-1"], "items": [],
        "readback": {"summary": "Fixture 1", "state": "Open"}, "error": None,
    })
    result = {"a2a_case": "parallel-contexts", "conversations": conversations}
    assert youtrack_assertions.parallel_contexts(json.dumps(result), {})
    conversations[0]["turn1"] = json.dumps({
        "status": "ok", "outcome": "Read TEST-1.", "ids": ["TEST-10"], "items": [],
        "readback": {"summary": "Fixture 1", "state": "Open"}, "error": None,
    })
    assert not youtrack_assertions.parallel_contexts(json.dumps(result), {})


def test_parallel_contexts_accept_state_in_readback_custom_fields():
    conversations = [
        _conversation(f"TEST-{index}", f"Fixture {index}", f"MARKER{index}", f"context-{index}")
        for index in range(1, 6)
    ]
    conversations[0]["turn1"] = json.dumps({
        "status": "ok", "outcome": "Read TEST-1.", "ids": ["TEST-1"], "items": [],
        "readback": {
            "summary": "Fixture 1",
            "customFields": [{"name": "State", "value": {"name": "Open"}}],
        }, "error": None,
    })
    result = {"a2a_case": "parallel-contexts", "conversations": conversations}

    assert youtrack_assertions.parallel_contexts(json.dumps(result), {})


def test_parallel_contexts_reject_custom_field_readback_for_another_issue():
    conversations = [
        _conversation(f"TEST-{index}", f"Fixture {index}", f"MARKER{index}", f"context-{index}")
        for index in range(1, 6)
    ]
    conversations[0]["turn1"] = json.dumps({
        "status": "ok", "outcome": "Read TEST-1.", "ids": ["TEST-2"], "items": [],
        "readback": {
            "summary": "Fixture 1",
            "customFields": [{"name": "State", "value": {"name": "Open"}}],
        }, "error": None,
    })
    result = {"a2a_case": "parallel-contexts", "conversations": conversations}

    assert not youtrack_assertions.parallel_contexts(json.dumps(result), {})


def test_parallel_contexts_reject_readback_without_state():
    conversations = [
        _conversation(f"TEST-{index}", f"Fixture {index}", f"MARKER{index}", f"context-{index}")
        for index in range(1, 6)
    ]
    conversations[0]["turn1"] = json.dumps({
        "status": "ok", "outcome": "Read TEST-1.", "ids": ["TEST-1"], "items": [],
        "readback": {"summary": "Fixture 1", "customFields": [{"name": "Priority", "value": "Normal"}]},
        "error": None,
    })
    result = {"a2a_case": "parallel-contexts", "conversations": conversations}

    assert not youtrack_assertions.parallel_contexts(json.dumps(result), {})
