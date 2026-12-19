"""Case storage. Hindsight is the memory; data.json keeps the structured fields for the UI."""
import json
import os
import re
from pathlib import Path

DATA = Path(os.getenv("PRECEDENT_DATA", "data.json"))


def load():
    if DATA.exists():
        return json.loads(DATA.read_text(encoding="utf-8"))
    return {"cases": [], "policies": []}


def save(db):
    tmp = DATA.with_suffix(".tmp")
    tmp.write_text(json.dumps(db, indent=2), encoding="utf-8")
    tmp.replace(DATA)


def use_hindsight():
    return bool(os.getenv("HINDSIGHT_API_KEY"))


def _bank():
    return os.getenv("HINDSIGHT_BANK_ID", "precedent-demo")


def _client():
    # A fresh client per call avoids event loop clashes with Streamlit's threads.
    from hindsight_client import Hindsight

    return Hindsight(
        base_url=os.getenv("HINDSIGHT_BASE_URL", "https://api.hindsight.vectorize.io"),
        api_key=os.getenv("HINDSIGHT_API_KEY"),
    )


def describe(case):
    text = (
        f"Case {case['id']} on {case['date']}. {case['tenant']} asked ({case['category']}): "
        f"{case['request']} The owner decided: {case['decision']}. Reason: {case['reason']}"
    )
    if case.get("outcome"):
        text += f" Outcome: {case['outcome']}. {case.get('outcome_note', '')}"
    return text


def retain(case):
    """Store or replace one case in Hindsight (same document_id overwrites)."""
    if not use_hindsight():
        return
    client = _client()
    try:
        client.retain(
            bank_id=_bank(),
            content=describe(case),
            document_id=case["id"],
            context="business exception decision",
            timestamp=f"{case['date']}T12:00:00Z",
        )
    finally:
        client.close()


def add_case(db, **fields):
    number = max((int(c["id"][1:]) for c in db["cases"]), default=0) + 1
    case = {"id": f"C{number}", "outcome": None, "outcome_note": "", **fields}
    retain(case)  # if memory fails, nothing is saved locally either
    db["cases"].append(case)
    save(db)
    return case


def set_outcome(db, case_id, outcome, note=""):
    case = next(c for c in db["cases"] if c["id"] == case_id)
    updated = {**case, "outcome": outcome, "outcome_note": note}
    retain(updated)
    case.update(updated)
    save(db)


STOP = set("a an the to of for i my can is on in and or with please this that be he she".split())


def _words(text):
    return {w for w in re.findall(r"[a-z]+", text.lower()) if w not in STOP}


def similar(db, request, category, limit=8):
    """Cases most relevant to a request, best first."""
    if not db["cases"]:
        return []
    by_id = {c["id"]: c for c in db["cases"]}
    if use_hindsight():
        client = _client()
        try:
            found = client.recall(bank_id=_bank(), query=f"{category}: {request}", budget="mid")
        finally:
            client.close()
        ids = dict.fromkeys(r.document_id for r in found.results if r.document_id in by_id)
        hits = [by_id[i] for i in ids]
        # Precedent only counts within the same kind of request.
        return [c for c in hits if c["category"] == category][:limit]
    # Offline preview: same category, ranked by shared words.
    want = _words(request)
    hits = [c for c in db["cases"] if c["category"] == category]
    return sorted(hits, key=lambda c: -len(want & _words(c["request"])))[:limit]


def reflect(request, category):
    """Ask Hindsight what pattern it sees in past decisions."""
    if not use_hindsight():
        return None
    client = _client()
    try:
        return client.reflect(
            bank_id=_bank(),
            query=(
                f"How has the owner handled '{category}' requests like: {request}? "
                "State the pattern, the exceptions and what outcomes followed, in under 80 words."
            ),
        ).text
    finally:
        client.close()


def reset():
    if use_hindsight():
        from hindsight_client_api.exceptions import NotFoundException

        client = _client()
        try:
            client.delete_bank(_bank())
        except NotFoundException:
            pass
        finally:
            client.close()
    DATA.unlink(missing_ok=True)
