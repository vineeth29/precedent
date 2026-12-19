import os
import sys
from pathlib import Path
from types import SimpleNamespace as NS

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import advisor
import memory
from seed import CATEGORIES, DEMO

SMALL = [
    dict(date="2026-07-03", tenant="Arjun", category="Late rent", request="Can I pay rent 10 days late? My salary is delayed.", decision="Approved", reason="First delay.", outcome="Good", outcome_note=""),
    dict(date="2026-08-04", tenant="Meera", category="Late rent", request="Can I pay rent a week late? Company payroll moved.", decision="Approved", reason="Payroll email.", outcome="Good", outcome_note=""),
    dict(date="2026-09-02", tenant="Kiran", category="Late rent", request="Can I pay rent 10 days late this month?", decision="Approved", reason="Sounded genuine.", outcome="Bad", outcome_note=""),
    dict(date="2026-11-05", tenant="Ravi", category="Late rent", request="Can I pay rent 10 days late? Salary delayed.", decision="Declined", reason="Was busy.", outcome=None, outcome_note=""),
    dict(date="2026-09-18", tenant="Sneha", category="Guest stay", request="Can my sister stay two nights?", decision="Approved", reason="Family.", outcome="Good", outcome_note=""),
    dict(date="2026-10-11", tenant="Rahul", category="Deposit", request="Can I pay the deposit in two parts?", decision="Approved", reason="New joiner.", outcome="Good", outcome_note=""),
]

ASK = "Can I pay rent 10 days late? My salary is delayed."


def setup(tmp_path, monkeypatch):
    monkeypatch.setattr(memory, "DATA", tmp_path / "data.json")
    monkeypatch.delenv("HINDSIGHT_API_KEY", raising=False)
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    return memory.load()


def test_demo_story(tmp_path, monkeypatch):
    db = setup(tmp_path, monkeypatch)
    assert advisor.advise(ASK, "V", [], [])["verdict"] == "Your call"
    for case in SMALL:
        memory.add_case(db, **case)
    cases = memory.similar(db, ASK, "Late rent")
    first = advisor.advise(ASK, "V", cases, [])
    assert first["verdict"] == "Approve with conditions" and first["contradiction"]
    memory.set_outcome(db, "C2", "Bad")
    assert advisor.advise(ASK, "V", memory.similar(db, ASK, "Late rent"), [])["verdict"] == "Decline"


def test_hindsight_path_and_failure(tmp_path, monkeypatch):
    db = setup(tmp_path, monkeypatch)
    monkeypatch.setenv("HINDSIGHT_API_KEY", "test")
    stored = {}

    class Fake:
        def retain(self, **kw):
            stored[kw["document_id"]] = kw["content"]

        def recall(self, **kw):
            return NS(results=[NS(document_id=i) for i in [*stored, *stored, "gone"]])

        def close(self):
            pass

    monkeypatch.setattr(memory, "_client", Fake)
    for case in SMALL:
        memory.add_case(db, **case)
    memory.set_outcome(db, "C1", "Bad")
    assert "Outcome: Bad" in stored["C1"] and len(stored) == len(SMALL)
    ids = [c["id"] for c in memory.similar(db, ASK, "Late rent")]
    assert ids == ["C1", "C2", "C3", "C4"]

    def boom(**kw):
        raise RuntimeError("down")

    monkeypatch.setattr(Fake, "retain", lambda self, **kw: boom())
    try:
        memory.add_case(db, **SMALL[0])
    except RuntimeError:
        pass
    assert len(memory.load()["cases"]) == len(SMALL)


def test_app_runs(tmp_path, monkeypatch):
    from streamlit.testing.v1 import AppTest

    setup(tmp_path, monkeypatch)
    at = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py"), default_timeout=30).run()
    next(b for b in at.button if b.label == "Load demo history").click().run()
    next(b for b in at.button if b.label == "Check precedent").click().run()
    assert not at.exception
    assert any(s.value in advisor.VERDICTS for s in at.subheader)


def test_demo_data_is_valid():
    assert len(DEMO) >= 25
    assert all(c["category"] in CATEGORIES for c in DEMO)
    assert all(c["decision"] in ("Approved", "Approved with conditions", "Declined") for c in DEMO)
    assert all(c["outcome"] in (None, "Good", "Bad") for c in DEMO)
    assert len({(c["tenant"], c["date"]) for c in DEMO}) == len(DEMO)
