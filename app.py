"""Hemija za Tačku — Sokratski tutor iz hemije (Streamlit app)."""

import streamlit as st

from config import SESSION_DEFAULTS
from styles import inject_css
from _pages import (
    page_start,
    page_learn,
    page_chat,
    render_sidebar,
)

st.set_page_config(page_title="Hemija za Tačku", layout="wide", page_icon="🧪")
inject_css()

for _k, _v in SESSION_DEFAULTS.items():
    if _k not in st.session_state:
        st.session_state[_k] = _v

render_sidebar()

PAGES = {
    "start": page_start,
    "learn": page_learn,
    "chat": page_chat,
}

page_fn = PAGES.get(st.session_state.page, page_start)
page_fn()
