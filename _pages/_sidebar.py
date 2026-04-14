"""Globalni sidebar — API ključ i navigacija."""

import streamlit as st

from config import SESSION_DEFAULTS


def render_sidebar():
    with st.sidebar:
        st.markdown(
            '<div class="sidebar-brand">'
            "<h3>🧪 Hemija za Tačku</h3>"
            "<p>Sokratski tutor · organska hemija</p>"
            "</div>",
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="sidebar-section-title">🔑 Pristup</div>',
            unsafe_allow_html=True,
        )

        api_key = st.text_input(
            "Gemini API ključ",
            type="password",
            value=st.session_state.api_key,
            help="Čuva se samo u memoriji sesije — ne šalje se nikuda osim na Google Gemini API.",
            label_visibility="collapsed",
            placeholder="Zalijepite API ključ ovdje...",
        )
        st.session_state.api_key = api_key

        st.markdown("")

        if st.session_state.page != "start":
            if st.button("📚 Sve teme", use_container_width=True):
                st.session_state.page = "start"
                st.session_state.current_topic = None
                st.session_state.chat_history = []
                st.session_state.chat_task = None
                st.rerun()

        if st.button("🔄 Resetuj sesiju", use_container_width=True):
            for k, v in SESSION_DEFAULTS.items():
                if k != "api_key":  # sačuvaj api ključ
                    st.session_state[k] = v if not isinstance(v, (dict, list)) else type(v)()
            st.rerun()

        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown(
            '<div class="sidebar-footer">Powered by Google Gemini AI</div>',
            unsafe_allow_html=True,
        )
