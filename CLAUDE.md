# Hemija Za Tačku

Streamlit app — Gemini AI kao sokratski tutor iz hemije za Tačku.
Srednjoškolski udžbenik (organska hemija: ugljeni hidrati, estri, masti, sapuni),
ALI Tačka tek počinje — NEMA predznanje. Gemini uvodi sve pojmove iz nule.

Tačka bira temu, Gemini joj drži čas: teorija → primjer → vježba → chat.

## Filozofija
**Sokratski tutoring** — Gemini NE daje direktan odgovor dok Tačka pokušava da riješi zadatak.
Umjesto toga postavlja navodeća pitanja, traži njeno razmišljanje, hvali tačne korake i
ispravlja greške. Direktno rješenje se pokazuje samo na eksplicitan zahtjev
("Pokaži rješenje") ili nakon što je Tačka dala potpun tačan odgovor.

**Noobara-friendly ton** — Tačka nije mnogo učila hemiju do sada. Gemini NE pretpostavlja
predznanje ni jedan pojam: šta je mol, šta je jednačina, šta je glukoza — sve se objašnjava
iz nule. Kratke rečenice, analogije iz života, nula žargona bez objašnjenja.

**Kostur zadataka** — skoro svi računski zadaci iz ove knjige imaju isti skeleton:
`m → n (n=m/M) → molarni odnos iz jednačine → n drugog → m drugog`, sa opcionim prinosom.
Sokratski prompt forsira Gemini da uvijek vraća Tačku na taj kostur umjesto da izmišlja
novu strategiju za svaki zadatak.

## Stack
- Python 3.11+ / Streamlit
- google-genai SDK — Gemini 2.5 Flash (sa multimodal image input za zadatke-slike)
- Pillow za image handling
- Bez baze — sve u `st.session_state`, **bez čuvanja progresa** (fresh start svaki put)

## Struktura
```
app.py              — Entry point: routing + init
config.py           — Konstante (model, session defaults)
gemini_client.py    — Gemini API wrapper: call_gemini(prompt, images=None)
prompts.py          — Prompt templateovi: teorija, primjer, vježba, sokratski chat
topics.py           — Biblioteka tema za 9. razred hemije
styles.py           — CSS
_pages/
  __init__.py       — Re-export
  sidebar.py        — API key + reset dugme
  start.py          — Lista tema (kartice)
  learn.py          — Ekran teme: tabovi Teorija / Primjer / Vježba
  chat.py           — Sokratski chat za rješavanje zadatka
```

## Flow
1. **start** — grid tema (Atom, Periodni sistem, Hemijske veze, Rastvori, ...)
2. **learn** — odabir teme, tabovi:
   - Teorija: Gemini generiše kratko objašnjenje
   - Primjer: Gemini pokaže urađeni primjer korak po korak
   - Vježba: Gemini zada zadatak → link na chat
3. **chat** — sokratski dijalog, Tacka rješava, Gemini navodi. Može uploadovati
   i sliku zadatka iz knjige (Gemini podržava image input).

## Gemini API pattern
```python
from google import genai
from google.genai import types

client = genai.Client(api_key=...)
parts = [prompt_text]
if image_bytes:
    parts.append(types.Part.from_bytes(data=image_bytes, mime_type="image/png"))
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=parts,
)
```

## Pokretanje
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Razlike od MaturaMat
- Nema timer-a, nema bodova, nema ocjena
- Nije linearan test-flow nego hub-and-spoke (biblioteka tema)
- Multimodal input (slike zadataka iz udžbenika/sveske)
- Chat je konverzacijski (čuva istoriju u okviru jedne teme)
- Sistem prompta forsira sokratski stil

## Commit stil
```
feat: Opis onoga što je dodato
fix:  Opis popravke
```
