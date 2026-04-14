"""Custom CSS — topla, edukativna estetika."""

import streamlit as st

GLOBAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

.stApp { font-family: 'Inter', sans-serif; }

/* ── Hero ─────────────────────────────── */
.hero {
    background: linear-gradient(135deg, #14532d 0%, #16a34a 50%, #4ade80 100%);
    color: white;
    padding: 2.5rem 2rem;
    border-radius: 16px;
    margin-bottom: 2rem;
    box-shadow: 0 10px 30px rgba(22, 163, 74, 0.25);
}
.hero h1 { color: white; margin: 0 0 0.5rem 0; font-size: 2.2rem; font-weight: 700; }
.hero p  { color: rgba(255,255,255,0.92); margin: 0; font-size: 1.05rem; max-width: 640px; }

/* ── Topic header (na learn/chat stranama) ────── */
.topic-header {
    background: #f0fdf4;
    border-left: 5px solid #16a34a;
    padding: 1.25rem 1.5rem;
    border-radius: 10px;
    margin-bottom: 1.5rem;
}
.topic-header h1 { margin: 0 0 0.25rem 0; color: #14532d; font-size: 1.6rem; }
.topic-header p  { margin: 0; color: #166534; }

/* ── Topic kartice (na start-u) ──────────────── */
.topic-desc {
    color: #475569;
    font-size: 0.9rem;
    min-height: 2.6rem;
    margin-bottom: 0.75rem;
}

/* ── Sidebar ─────────────────────────────────── */
.sidebar-brand {
    background: linear-gradient(135deg, #14532d, #16a34a);
    color: white;
    padding: 1.25rem;
    border-radius: 10px;
    margin-bottom: 1.25rem;
}
.sidebar-brand h3 { color: white; margin: 0 0 0.25rem 0; font-size: 1.1rem; }
.sidebar-brand p  { color: rgba(255,255,255,0.88); margin: 0; font-size: 0.8rem; }

.sidebar-section-title {
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #64748b;
    font-weight: 600;
    margin-bottom: 0.5rem;
}

.sidebar-footer {
    text-align: center;
    font-size: 0.75rem;
    color: #94a3b8;
}

/* ── Chat ─────────────────────────────────── */
[data-testid="stChatMessage"] {
    border-radius: 12px;
    padding: 0.25rem 0.5rem;
}
</style>
"""


def inject_css():
    st.markdown(GLOBAL_CSS, unsafe_allow_html=True)
