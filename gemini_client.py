"""Gemini API wrapper — jedino mjesto koje komunicira sa Google AI.

Podržava i tekst i slike (multimodal input), jer Tacka može uploadovati fotke
zadataka iz udžbenika ili sveske.
"""

from typing import Iterable

import streamlit as st
from google import genai
from google.genai import types

from config import DEFAULT_MODEL


def call_gemini(
    prompt: str,
    images: Iterable[bytes] | None = None,
    history: list[dict] | None = None,
) -> str:
    """Šalje prompt (i opciono slike + istoriju razgovora) Gemini-ju.

    Args:
        prompt: Tekstualni prompt (trenutna poruka korisnika).
        images: Opciona lista slika kao bytes (PNG/JPEG).
        history: Opciona istorija u formatu
                 [{"role": "user"|"model", "content": str}, ...]
                 — koristi se u chat modu da Gemini ima kontekst prethodnih poruka.

    Returns:
        Tekstualni odgovor od Gemini-ja.
    """
    client = genai.Client(api_key=st.session_state.api_key)

    contents = []

    if history:
        for msg in history:
            role = "user" if msg["role"] == "user" else "model"
            contents.append(
                types.Content(role=role, parts=[types.Part.from_text(text=msg["content"])])
            )

    current_parts: list = [types.Part.from_text(text=prompt)]
    if images:
        for img in images:
            current_parts.append(
                types.Part.from_bytes(data=img, mime_type="image/png")
            )
    contents.append(types.Content(role="user", parts=current_parts))

    response = client.models.generate_content(
        model=DEFAULT_MODEL,
        contents=contents,
    )
    return response.text
