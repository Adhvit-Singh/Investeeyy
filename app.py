"""Investeeyy web app (Streamlit).

Run:  streamlit run app.py
"""

from __future__ import annotations

import streamlit as st

from investeeyy import DOMAINS, build_default_matcher
from investeeyy.data import STAGES

st.set_page_config(page_title="Investeeyy", page_icon="💡", layout="wide")

EXAMPLES = {
    "Farm sensors": (
        "Cheap soil moisture sensors with an app that tells small farmers exactly when to water their crops."
    ),
    "Kirana credit": "Short-term loans for neighbourhood grocery shops based on their UPI transaction history.",
    "Exam prep": "An adaptive mock test app for JEE and NEET students that focuses on each student's weak topics.",
    "EV charging": "A network of fast chargers for electric scooters at petrol pumps and malls.",
}


@st.cache_resource(show_spinner="Loading the language model (first run downloads ~90 MB)...")
def get_matcher():
    return build_default_matcher()


def bar(value: float) -> float:
    return max(0.0, min(1.0, value))


st.title("💡 Investeeyy")
st.caption(
    "Describe your startup. Investeeyy finds the closest business domains and ranks "
    "investors by how similar their thesis and portfolio are to your idea."
)
st.info("All investors, firms and portfolio companies in this demo are fictional.", icon="ℹ️")

if "pitch" not in st.session_state:
    st.session_state.pitch = ""

cols = st.columns(len(EXAMPLES))
for col, (label, text) in zip(cols, EXAMPLES.items(), strict=True):
    if col.button(label, use_container_width=True):
        st.session_state.pitch = text

pitch = st.text_area(
    "Your startup pitch",
    key="pitch",
    height=120,
    placeholder="e.g. An app that helps small restaurants manage orders from every delivery platform in one place.",
)

if not pitch.strip():
    st.stop()

matcher = get_matcher()
predictions = matcher.predict_domains(pitch, k=3)

st.subheader("1. Closest domains")
dcols = st.columns(3)
for col, pred in zip(dcols, predictions, strict=False):
    with col:
        st.metric(pred.domain, f"{pred.similarity:.2f}")
        st.progress(bar(pred.similarity))
st.caption("Cosine similarity between your pitch and each domain (higher is closer).")

st.subheader("2. Matching investors")
left, right = st.columns([2, 1])
options = [p.domain for p in predictions] + ["All domains"]
choice = left.radio("Search investors in", options, horizontal=True)
other = left.selectbox("...or pick any domain", ["(none)"] + list(DOMAINS))
stages = right.multiselect("Stage", list(STAGES))

domain = None if choice == "All domains" else choice
if other != "(none)":
    domain = other

matches = matcher.match_investors(pitch, domain=domain, stages=stages, top_k=5)
if not matches:
    st.warning("No investors match these filters. Try another domain or remove the stage filter.")

for rank, m in enumerate(matches, start=1):
    inv = m.investor
    with st.container(border=True):
        c1, c2 = st.columns([3, 1])
        with c1:
            st.markdown(f"**#{rank} {inv.name}**, {inv.firm} · {inv.location}")
            st.caption(
                f"{', '.join(inv.domains)} · {', '.join(inv.stages)} · cheque {inv.check_size} · "
                f"{inv.years_investing} yrs, {inv.deals} deals"
            )
            st.write(
                f"Closest portfolio company: **{m.closest_company}** (similarity {m.closest_company_similarity:.2f})"
            )
            with st.expander("Thesis and portfolio"):
                st.write(inv.thesis)
                for company in inv.portfolio:
                    st.markdown(f"- **{company.name}** ({company.domain}): {company.description}")
                st.caption(f"Contact (fictional): {inv.email}")
        with c2:
            st.metric("Match score", f"{m.score:.2f}")
            st.progress(bar(m.score))
