"""Precedent: case law for business exceptions."""
import os

from datetime import date

import streamlit as st
from dotenv import load_dotenv

import advisor
import memory
from seed import CATEGORIES, DEMO

load_dotenv()
st.set_page_config(page_title="Precedent", page_icon="⚖️", layout="centered")
db = memory.load()


def guard(action, *args, **kwargs):
    """Show service errors on screen; never pretend something was saved."""
    try:
        return action(*args, **kwargs)
    except Exception as error:
        st.error(f"That didn't work: {type(error).__name__}: {str(error)[:300]}")
        st.stop()


with st.sidebar:
    st.header("Setup")
    st.write("Memory:", "**Hindsight**" if memory.use_hindsight() else "offline preview")

    st.write("Advisor:", "**Groq**" if os.getenv("GROQ_API_KEY") else "offline rules")
    use_memory = st.toggle("Use memory", value=True, help="Turn off to show the before/after")
    if st.button("Load demo history", disabled=bool(db["cases"])):
        bar = st.progress(0.0, "Remembering past cases...")
        for i, case in enumerate(DEMO, 1):
            guard(memory.add_case, db, **case)
            bar.progress(i / len(DEMO))
        st.rerun()
    sure = st.checkbox("I want to erase everything")
    if st.button("Reset memory", disabled=not sure):
        guard(memory.reset)
        st.session_state.clear()
        st.rerun()

st.title("⚖️ Precedent")
st.caption("Courts remember their past decisions. Now your business does too.")

with st.form("ask"):
    tenant = st.text_input("Who is asking?", "Vikram")
    category = st.selectbox("Type of request", CATEGORIES)
    request = st.text_area("Request", "Can I pay rent 10 days late? My salary is delayed.")
    asked = st.form_submit_button("Check precedent", type="primary")

if asked and request.strip() and tenant.strip():
    with st.spinner("Looking through past decisions..."):
        cases = guard(memory.similar, db, request, category) if use_memory else []
        policies = [p["text"] for p in db["policies"] if p["category"] == category] if use_memory else []
        st.session_state.result = {
            "tenant": tenant.strip(),
            "category": category,
            "request": request.strip(),
            "cases": cases,
            "advice": guard(advisor.advise, request, tenant, cases, policies),
            "pattern": guard(memory.reflect, request, category) if cases else None,
        }

result = st.session_state.get("result")
if result:
    advice = result["advice"]
    with st.container(border=True):
        st.subheader(advice["verdict"])
        st.write(advice["why"])
        if advice["conditions"]:
            st.info(advice["conditions"])
        if advice["contradiction"]:
            st.error("**You're being inconsistent.** " + advice["contradiction"])
        if result["pattern"]:
            st.markdown("**Pattern Hindsight sees**")
            st.write(result["pattern"])
    if result["cases"]:
        st.markdown("**Similar cases**")
        for c in result["cases"]:
            st.write(f"{c['id']} · {c['tenant']} · {c['decision']} · outcome: {c['outcome'] or 'not recorded'}")
    with st.form("decide"):
        st.markdown("**Your decision**")
        decision = st.radio("Decision", ["Approved", "Approved with conditions", "Declined"], horizontal=True, label_visibility="collapsed")
        reason = st.text_input("Why?")
        if st.form_submit_button("Remember this"):
            if reason.strip():
                guard(memory.add_case, db, date=date.today().isoformat(), tenant=result["tenant"],
                      category=result["category"], request=result["request"], decision=decision, reason=reason.strip())
                del st.session_state.result
                st.rerun()
            else:
                st.warning("Add a reason. It is what makes this useful later.")

if db["cases"]:
    st.divider()
    st.subheader("Case timeline")
    for c in sorted(db["cases"], key=lambda c: (c["date"], int(c["id"][1:])), reverse=True):
        mark = {"Good": "🟢", "Bad": "🔴"}.get(c["outcome"], "⚪")
        with st.expander(f"{mark} {c['id']} · {c['tenant']} · {c['category']} · {c['decision']}"):
            st.write(c["request"])
            st.caption(f"{c['date']} · Reason: {c['reason']} {c['outcome_note']}")
            good, bad = st.columns(2)
            for column, label in ((good, "Good"), (bad, "Bad")):
                if column.button(f"{label} outcome", key=f"{label}-{c['id']}"):
                    guard(memory.set_outcome, db, c["id"], label)
                    st.session_state.pop("result", None)
                    st.rerun()

st.divider()
st.subheader("Policies")
st.caption("An exception never becomes a rule on its own. Only you can add one.")
for p in db["policies"]:
    st.write(f"**{p['category']}:** {p['text']}")
with st.form("policy", clear_on_submit=True):
    p_category = st.selectbox("Applies to", CATEGORIES)
    p_text = st.text_input("New policy")
    if st.form_submit_button("Add policy") and p_text.strip():
        db["policies"].append({"category": p_category, "text": p_text.strip()})
        memory.save(db)
        st.rerun()
