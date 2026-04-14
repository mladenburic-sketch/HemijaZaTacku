"""Biblioteka tema — prati udžbenik iz kog Tačka uči.

Srednja škola, organska hemija: Poglavlja "Estri, masti i ulja, sapuni"
i "Ugljeni hidrati". Svaka tema ima `prerequisites` koje Gemini treba da
objasni "iz temelja" ako Tačka još nije savladala — jer ona tek počinje.
"""

TOPICS = [
    # ── Temeljna stehiometrija (prerequisite za sve ostalo) ──
    {
        "id": "mol_osnove",
        "emoji": "🧮",
        "title": "Mol i molarna masa",
        "description": "Osnovna jedinica hemijskog računanja — šta je mol i kako se koristi formula n = m/M.",
        "keywords": [
            "mol (količina supstance)",
            "molarna masa M (g/mol)",
            "Avogadrov broj (6·10²³)",
            "formula n = m/M",
        ],
        "level": "temelj",
    },
    {
        "id": "jednacine_odnos",
        "emoji": "⚖️",
        "title": "Jednačine i molarni odnos",
        "description": "Kako iz hemijske jednačine pročitati odnos količina (mol : mol) i preći s reaktanta na proizvod.",
        "keywords": [
            "koeficijenti u jednačini",
            "molarni odnos",
            "pravilo trojke (n₁/a = n₂/b)",
        ],
        "level": "temelj",
    },
    {
        "id": "prinos",
        "emoji": "📉",
        "title": "Prinos reakcije (η)",
        "description": "Zašto je stvarni prinos manji od teoretskog i kako računati sa η = m(prak.)/m(teor.).",
        "keywords": [
            "teoretski vs. stvarni prinos",
            "η (eta) = prinos",
            "maseni udio primjesa ω",
        ],
        "level": "temelj",
    },

    # ── Ugljeni hidrati (Poglavlje 12) ───────────────────────
    {
        "id": "uh_podjela",
        "emoji": "🍞",
        "title": "Ugljeni hidrati — podjela",
        "description": "Monosaharidi, disaharidi, polisaharidi. Glukoza, fruktoza, saharoza, skrob, celuloza.",
        "keywords": [
            "mono- / di- / polisaharidi",
            "opšta formula Cₙ(H₂O)ₘ",
            "aldoze i ketoze",
            "glukoza C₆H₁₂O₆",
        ],
        "level": "poglavlje 12",
    },
    {
        "id": "reakcije_glukoze",
        "emoji": "🪞",
        "title": "Reakcije glukoze",
        "description": "Oksidacija (Ag₂O — reakcija srebrnog ogledala), adicija H₂ (sorbitol), alkoholno vrenje.",
        "keywords": [
            "oksidacija sa Ag₂O → glukonska kiselina",
            "adicija vodonika → heksanol (sorbitol)",
            "alkoholno vrenje (zimaza) → etanol + CO₂",
        ],
        "level": "poglavlje 12",
    },
    {
        "id": "hidroliza_secera",
        "emoji": "💦",
        "title": "Hidroliza saharoze i skroba",
        "description": "Kako se di- i polisaharidi razlažu u kiseloj sredini — saharoza → glukoza+fruktoza, skrob → glukoza.",
        "keywords": [
            "hidroliza saharoze u kiseloj sredini",
            "(C₆H₁₀O₅)ₙ + nH₂O → nC₆H₁₂O₆",
            "invertni šećer",
        ],
        "level": "poglavlje 12",
    },

    # ── Estri, masti i sapuni (Poglavlje 11) ─────────────────
    {
        "id": "estri_osnove",
        "emoji": "🍐",
        "title": "Estri — esterifikacija i hidroliza",
        "description": "Kako nastaju estri iz karboksilne kiseline i alkohola, i kako se ponovo razlažu.",
        "keywords": [
            "R–COOH + R'–OH ⇌ R–COO–R' + H₂O",
            "esterifikacija (kisela sredina, H₂SO₄)",
            "hidroliza estra",
            "naziv: -oat",
        ],
        "level": "poglavlje 11",
    },
    {
        "id": "masti_ulja",
        "emoji": "🧈",
        "title": "Masti i ulja (triacilgliceroli)",
        "description": "Masti = estri glicerola i viših masnih kiselina. Zasićene/nezasićene, tečne/čvrste.",
        "keywords": [
            "glicerol + 3 masne kiseline",
            "stearinska, palmitinska, oleinska kiselina",
            "triglicerid (triacilglicerol)",
            "hidrogenizacija (ulje → margarin)",
        ],
        "level": "poglavlje 11",
    },
    {
        "id": "sapuni",
        "emoji": "🫧",
        "title": "Sapuni i saponifikacija",
        "description": "Kako se masti sa NaOH/KOH pretvaraju u sapune. Natrijumove i kalijumove soli masnih kiselina.",
        "keywords": [
            "mast + 3 NaOH → glicerol + 3 sapun",
            "saponifikacija (alkalna hidroliza)",
            "natrijum-stearat (tvrdi sapun)",
            "kalijum-stearat (tečni sapun)",
        ],
        "level": "poglavlje 11",
    },
]


def get_topic(topic_id: str) -> dict | None:
    return next((t for t in TOPICS if t["id"] == topic_id), None)
