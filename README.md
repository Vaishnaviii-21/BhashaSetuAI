# Bhasha Setu AI

A multilingual AI-powered assistant that helps rural citizens, elderly people, and people with low literacy understand and access Indian government services.

---

## What it does

- Explains government schemes in plain, simple language.
- Guides users step-by-step through application and complaint processes.
- Supports English, Hindi, Bhojpuri, Awadhi, and Braj Bhasha.
- Works with text and voice input.
- Saves conversation history for logged-in users.

---

## Target users

Rural and semi-urban citizens of Uttar Pradesh, particularly those with limited reading skills or low digital literacy. The interface is designed for first-time smartphone users.

---

## Disclaimer

Bhasha Setu AI is an independent AI assistant. It is not affiliated with any government department and cannot guarantee scheme eligibility or outcomes.

---

## Running the app locally

**1. Clone the repository**

```bash
git clone <repo-url>
cd BhashaSetuAI
```

**2. Create a virtual environment**

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Set up environment variables**

```bash
cp .env.example .env
# Edit .env and fill in real values (Stage 2 onwards)
```

**5. Run the app**

```bash
streamlit run app.py
```

---

## Project structure

```
BhashaSetuAI/
├── app.py                  Entry point — routing via st.navigation
├── .streamlit/
│   └── config.toml         Theme and server settings
├── assets/
│   ├── styles.css          Shared design system CSS
│   └── logo.png            App logo
├── pages/                  One file per screen
├── components/             Reusable UI components
├── services/               External API and database calls
├── locales/                UI strings per language (JSON)
└── config/                 Backend SDK configuration (Stage 2)
```

---

## Build stages

**Stage 1 — Visual frontend** (current)
All screens built and reviewed with static placeholder content.

**Stage 2 — Backend integration**
Firebase Authentication, Gemini AI, Firestore conversation history.

---

## Languages

| Language | Code | Region |
|---|---|---|
| English | en | Default |
| Hindi | hi | Uttar Pradesh |
| Bhojpuri | bho | Eastern UP |
| Awadhi | awa | Central UP |
| Braj Bhasha | braj | Western UP |

---

## Tech stack

- **Framework:** Python + Streamlit
- **Authentication:** Firebase Auth (JS SDK + Admin SDK) — Stage 2
- **AI:** Google Gemini API — Stage 2
- **Database:** Firebase Firestore — Stage 2
- **Voice:** Web Speech API — Stage 2
