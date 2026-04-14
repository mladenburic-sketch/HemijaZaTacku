"""Sokratski chat ekran — Tacka rješava zadatak uz Gemini tutor-a."""

import streamlit as st

from gemini_client import call_gemini
from prompts import prompt_chat_system


def _ensure_system_message():
    """Dodaj sistemsku (intro) poruku ako chat tek počinje."""
    if st.session_state.chat_history:
        return

    system_prompt = prompt_chat_system(
        st.session_state.current_topic,
        st.session_state.chat_task,
    )
    with st.spinner("Tutor se sprema..."):
        try:
            opening = call_gemini(system_prompt)
        except Exception as e:
            st.error(f"Greška: {e}")
            return

    st.session_state.chat_history.append(
        {"role": "user", "content": system_prompt, "hidden": True}
    )
    st.session_state.chat_history.append(
        {"role": "model", "content": opening, "hidden": False}
    )


def page_chat():
    topic = st.session_state.current_topic
    task = st.session_state.chat_task

    header_title = (
        f"{topic['emoji']} {topic['title']} — razgovor"
        if topic
        else "💬 Razgovor sa tutorom"
    )
    st.markdown(
        f'<div class="topic-header"><h1>{header_title}</h1></div>',
        unsafe_allow_html=True,
    )

    if task:
        with st.expander("📝 Zadatak", expanded=False):
            st.markdown(task)

    _ensure_system_message()

    for msg in st.session_state.chat_history:
        if msg.get("hidden"):
            continue
        avatar = "🧪" if msg["role"] == "model" else "👧"
        with st.chat_message(msg["role"], avatar=avatar):
            if msg.get("image_preview"):
                st.image(msg["image_preview"], width=300)
            st.markdown(msg["content"])

    st.markdown("---")
    uploaded = st.file_uploader(
        "📷 Pošalji sliku zadatka iz knjige ili sveske (opciono)",
        type=["png", "jpg", "jpeg"],
        key=f"uploader_{len(st.session_state.chat_history)}",
    )

    user_input = st.chat_input("Napiši odgovor, pitanje ili zamoli za hint...")

    if user_input or uploaded:
        image_bytes = uploaded.getvalue() if uploaded else None
        images = [image_bytes] if image_bytes else None

        display_text = user_input or "*(poslala sliku)*"
        st.session_state.chat_history.append(
            {
                "role": "user",
                "content": display_text,
                "hidden": False,
                "image_preview": image_bytes,
            }
        )

        history_for_api = [
            {"role": m["role"], "content": m["content"]}
            for m in st.session_state.chat_history[:-1]
        ]

        with st.spinner("Tutor razmišlja..."):
            try:
                reply = call_gemini(
                    prompt=user_input or "Evo slike zadatka. Šta vidiš?",
                    images=images,
                    history=history_for_api,
                )
            except Exception as e:
                st.error(f"Greška: {e}")
                return

        st.session_state.chat_history.append(
            {"role": "model", "content": reply, "hidden": False}
        )
        st.rerun()
