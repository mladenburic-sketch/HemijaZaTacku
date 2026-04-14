"""Ekran učenja pojedinačne teme — tabovi Teorija / Primjer / Vježba."""

import streamlit as st

from gemini_client import call_gemini
from prompts import prompt_teorija, prompt_primjer, prompt_vjezba

TAB_KEYS = ["teorija", "primjer", "vjezba"]
TAB_LABELS = {
    "teorija": "📖 Teorija",
    "primjer": "💡 Urađeni primjer",
    "vjezba": "✏️ Vježba",
}


def _get_or_generate(topic: dict, tab: str) -> str:
    """Cache-ovano generisanje — isti tab/temu ne zovi dvaput u istoj sesiji."""
    cache_key = (topic["id"], tab)
    if cache_key in st.session_state.learn_cache:
        return st.session_state.learn_cache[cache_key]

    prompt_fn = {
        "teorija": prompt_teorija,
        "primjer": prompt_primjer,
        "vjezba": prompt_vjezba,
    }[tab]

    with st.spinner(f"Gemini priprema {TAB_LABELS[tab].split(' ', 1)[1].lower()}..."):
        try:
            text = call_gemini(prompt_fn(topic))
        except Exception as e:
            st.error(f"Greška pri pozivanju Gemini API-ja: {e}")
            return ""

    st.session_state.learn_cache[cache_key] = text
    return text


def page_learn():
    topic = st.session_state.current_topic
    if topic is None:
        st.session_state.page = "start"
        st.rerun()
        return

    st.markdown(
        f'<div class="topic-header">'
        f'<h1>{topic["emoji"]} {topic["title"]}</h1>'
        f'<p>{topic["description"]}</p>'
        f'</div>',
        unsafe_allow_html=True,
    )

    tab_cols = st.columns(len(TAB_KEYS))
    for i, key in enumerate(TAB_KEYS):
        with tab_cols[i]:
            is_active = st.session_state.learn_tab == key
            if st.button(
                TAB_LABELS[key],
                use_container_width=True,
                type="primary" if is_active else "secondary",
                key=f"tab_{key}",
            ):
                st.session_state.learn_tab = key
                st.rerun()

    st.markdown("---")

    active = st.session_state.learn_tab
    text = _get_or_generate(topic, active)

    if text:
        with st.container(border=True):
            st.markdown(text)

    st.markdown("")

    if active == "vjezba" and text:
        col1, col2 = st.columns([1, 1])
        with col1:
            if st.button(
                "💬 Riješi sa tutorom",
                type="primary",
                use_container_width=True,
            ):
                st.session_state.chat_task = text
                st.session_state.chat_history = []
                st.session_state.page = "chat"
                st.rerun()
        with col2:
            if st.button("🔄 Drugi zadatak", use_container_width=True):
                st.session_state.learn_cache.pop((topic["id"], "vjezba"), None)
                st.rerun()

    elif active != "vjezba":
        if st.button("💬 Imam pitanje za tutora", use_container_width=True):
            st.session_state.chat_task = None
            st.session_state.chat_history = []
            st.session_state.page = "chat"
            st.rerun()
