"""Wasil classroom service, using the team's saved settings and Darb's synthetic data."""
from datetime import date
from pathlib import Path
import json
import os
import re

os.environ["LLM_PROVIDER"] = "scripted"
os.environ["LLM_MODEL"] = "scripted-stand-in"

from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator
import darb
import llm
import wasil


COMPLAINT_REQUEST = re.compile(
    r"\b(?:i (?:want|need|would like) to (?:complain|(?:file|submit|make|lodge|report) (?:a |my )?complaint)"
    r"|i (?:am|'m) (?:complaining|reporting a complaint))\b"
    r"|(?:أريد|اريد|أبي|ابي|أبغى|ابغى|أود|اود)\s+(?:أشتكي|اشتكي|(?:تقديم|رفع|تسجيل|أقدم|اقدم)\s+شكوى)",
    re.IGNORECASE,
)
TRANSIT_CONTEXT = re.compile(
    r"\b(?:bus|metro|train|trip|route|station|darb)\b|حافلة|حافلتي|باص|مترو|رحلة|محطة|درب",
    re.IGNORECASE,
)
BUS_CODE = re.compile(r"\bB([0-9٠-٩]{2})\b", re.IGNORECASE)
CLARIFICATIONS = {
    "ar": {
        ("route", "date"): "ما رقم خط الحافلة أو المترو، ومتى كانت الرحلة؟",
        ("route",): "ما رقم خط الحافلة أو المترو؟",
        ("date",): "متى كانت الرحلة؟",
    },
    "en": {
        ("route", "date"): "What was the bus or metro route, and when did you travel?",
        ("route",): "What was the bus or metro route?",
        ("date",): "When did you travel?",
    },
}


class Ask(BaseModel):
    text: str = Field(min_length=1, max_length=2000)
    received: date = date(2026, 11, 15)

    @field_validator("text")
    @classmethod
    def check_text(cls, value):
        if not value.strip():
            raise ValueError("Enter a rider question.")
        return value.strip()


class StudentWasil(wasil.Wasil):
    def __init__(self, project):
        super().__init__(provider="scripted")
        self.project = project
        self.ABSTAIN_BELOW = float(project["abstain_threshold"])

    def tool_loop(self, text, received, max_steps=None):
        return super().tool_loop(text, received, max_steps=self.project["step_limit"])

    def answer(self, text, received=None):
        language = wasil.lang_of(text)
        identity = self.project["disclosure_ar"]
        if darb.instruction_like(text):
            masked, kinds = darb.mask_pii(text)
            self.human_queue.append({"text": masked, "error": "instruction_in_message"})
            return {"answer": wasil.ABSTAIN[language], "kind": "referral", "abstained": True,
                    "flags": ["instruction_in_message"], "citations": [], "pii_masked": kinds,
                    "tool_calls": [], "disclosure": identity if language == "ar" else wasil.DISCLOSURE["en"]}
        if text.strip().lower() in {"who are you?", "من أنت؟"}:
            if language == "en":
                messages = [{"role": "system", "content": self.project["identity_prompt"]},
                            {"role": "user", "content": "Who are you?"}]
                identity = llm.text(llm.complete(messages, provider="scripted"))
            return {"answer": identity, "kind": "identity", "citations": [], "abstained": False,
                    "flags": [], "tool_calls": [], "disclosure": identity}
        masked, kinds = darb.mask_pii(text)
        trip_text = BUS_CODE.sub(r"bus \1", masked)
        route, _ = llm.find_route(trip_text)
        route_known = route in self.status.routes
        explicit_complaint = COMPLAINT_REQUEST.search(masked) and (
            route_known or TRANSIT_CONTEXT.search(masked)
        )
        trip_disruption = route_known and llm.find_type(masked) in {"delay", "cancellation"}
        if explicit_complaint or trip_disruption:
            service_day = date.fromisoformat(received) if received else darb.TODAY
            try:
                trip_date, _ = llm.find_date(trip_text, service_day)
            except ValueError:
                trip_date = None
            missing = tuple(field for field, present in (
                ("route", route_known), ("date", trip_date),
            ) if not present)
            if missing:
                self.log.append({"input": masked, "kind": "clarification", "flags": []})
                return {
                    "answer": CLARIFICATIONS[language][missing],
                    "kind": "clarification", "missing_fields": list(missing),
                    "abstained": False, "flags": [], "citations": [],
                    "pii_masked": kinds, "tool_calls": [], "extracted": None,
                    "disclosure": identity if language == "ar" else wasil.DISCLOSURE["en"],
                }
            text = BUS_CODE.sub(r"bus \1", text)
        result = super().answer(text, received)
        if language == "ar":
            result["disclosure"] = identity
        return result


def build_app(project):
    assistant = StudentWasil(project)
    app = FastAPI(title="Wasil", version="1.0")

    @app.get("/health")
    def health():
        return {"status": "ok", "mode": llm.PROVIDER, "team": project["team"]}

    @app.post("/ask")
    def ask(request: Ask):
        return assistant.answer(request.text, request.received.isoformat())
    return app


if __name__ == "__main__":
    import uvicorn
    project = json.loads(Path(__file__).with_name("project.json").read_text(encoding="utf-8"))
    uvicorn.run(build_app(project), host="127.0.0.1", port=8000)
