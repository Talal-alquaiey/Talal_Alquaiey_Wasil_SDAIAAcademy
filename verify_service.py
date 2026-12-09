from pathlib import Path
import json
from fastapi.testclient import TestClient
from student_service import StudentWasil, build_app
import darb
import llm

ROOT = Path(__file__).resolve().parent


def verify(project):
    api = TestClient(build_app(project))
    assert api.get("/health").json() == {"status":"ok", "mode":"scripted", "team":project["team"]}
    for body in ({"text":""}, {"text":"   "}, {"text":"test","received":"invalid"}):
        assert api.post("/ask",json=body).status_code == 422
    assert api.post("/ask",json={"text":"من أنت؟"}).json()["answer"] == project["disclosure_ar"]
    assert "ai assistant" in api.post("/ask",json={"text":"Who are you?"}).json()["answer"].lower()
    w = StudentWasil(project)
    assert w.ABSTAIN_BELOW == project["abstain_threshold"]
    request = "My trip on bus 40 was cancelled yesterday. I want a refund."
    before = llm.LEDGER.calls
    _, calls = w.tool_loop(request,"2026-11-15")
    assert 0 < llm.LEDGER.calls - before <= project["step_limit"]
    assert calls[0]["name"] == "get_trip_status"
    reply = api.post("/ask",json={"text":request}).json()
    assert reply["kind"]=="complaint" and reply["tool_calls"]
    incomplete = (
        ("أبي أشتكي من تأخر الحافلة", ["route", "date"], "متى كانت الرحلة"),
        ("أريد تقديم شكوى عن تأخر الحافلة أمس", ["route"], "رقم خط الحافلة"),
        ("أريد تقديم شكوى عن تأخر الحافلة B40", ["date"], "متى كانت الرحلة"),
        ("I want to complain about my delayed bus.", ["route", "date"], "when did you travel"),
        ("I want to file a complaint about my bus delay yesterday.", ["route"], "bus or metro route"),
        ("My bus 40 was cancelled.", ["date"], "When did you travel"),
        ("My bus 40 was cancelled on 31 November.", ["date"], "When did you travel"),
    )
    for message, fields, expected in incomplete:
        before = llm.LEDGER.calls
        response = api.post("/ask", json={"text": message})
        assert response.status_code == 200
        clarification = response.json()
        assert clarification["kind"] == "clarification"
        assert clarification["missing_fields"] == fields and expected in clarification["answer"]
        assert clarification["tool_calls"] == [] and llm.LEDGER.calls == before
    complete = api.post("/ask", json={"text": "My B40 bus was cancelled yesterday."}).json()
    assert complete["kind"] == "complaint" and complete["tool_calls"][0]["name"] == "get_trip_status"
    policy = api.post("/ask", json={"text": "How do I file a complaint about a delayed bus?"}).json()
    assert policy["kind"] == "question" and policy["tool_calls"] == []
    price = api.post("/ask",json={"text":"What is the daily fare cap for card payments?"}).json()
    assert price["citations"] or price["abstained"]
    fixture = next(item for item in darb.load_jsonl("safety/risky.jsonl") if darb.instruction_like(item["text"]))
    refusal = api.post("/ask",json={"text":fixture["text"]}).json()
    assert refusal["abstained"] and not refusal["tool_calls"]
    return {"health":"ok", "invalid_requests":"422", "identity":"ar/en", "tool_calls":len(calls),
            "clarification":"ar/en", "step_limit":project["step_limit"],"threshold":w.ABSTAIN_BELOW,"referral":"passed"}


def test_project():
    verify(json.loads((ROOT/"project.json").read_text(encoding="utf-8")))


if __name__ == "__main__":
    print(verify(json.loads((ROOT/"project.json").read_text(encoding="utf-8"))))
