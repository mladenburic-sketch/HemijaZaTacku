"""Početni ekran — grid tema."""

import streamlit as st

from topics import TOPICS


def page_start():
    st.markdown(
        '<div class="hero">'
        "<h1>🧪 Hemija za Tačku</h1>"
        "<p>Bira temu, a ja ću te voditi kroz učenje — teoriju, primjer i vježbu. "
        "Kad zaglaviš, razgovaramo.</p>"
        "</div>",
        unsafe_allow_html=True,
    )

    if not st.session_state.api_key.strip():
        st.info("👈 Unesi Gemini API ključ u sidebaru da bi mogli početi.")
        return

    st.markdown("### Biraj temu")
    st.markdown("")

    cols = st.columns(3)
    for i, topic in enumerate(TOPICS):
        with cols[i % 3]:
            with st.container(border=True):
                st.markdown(f"### {topic['emoji']} {topic['title']}")
                st.markdown(
                    f'<div class="topic-desc">{topic["description"]}</div>',
                    unsafe_allow_html=True,
                )
                if st.button(
                    "Otvori →",
                    key=f"topic_{topic['id']}",
                    use_container_width=True,
                ):
                    st.session_state.current_topic = topic
                    st.session_state.learn_tab = "teorija"
                    st.session_state.page = "learn"
                    st.rerun()
