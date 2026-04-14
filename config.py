"""Konstante i konfiguracija za Hemija Za Tačku."""

DEFAULT_MODEL = "gemini-2.5-flash"

MAX_API_RETRIES = 2

SESSION_DEFAULTS = {
    "page": "start",
    "api_key": "",
    "current_topic": None,        # dict iz topics.TOPICS
    "learn_tab": "teorija",       # "teorija" | "primjer" | "vjezba"
    "learn_cache": {},            # {(topic_id, tab): tekst} — ne šalje isti prompt dvaput u jednoj sesiji
    "chat_history": [],           # [{"role": "user"|"model", "content": str, "image": bytes|None}]
    "chat_task": None,            # tekst trenutnog zadatka koji Tacka rješava (može biti None)
}
