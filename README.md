# Bhasha Setu AI

Government services explained in simple language, by text or voice.

**Live demo:** https://bhashasetuai-nwwrhwaa8m9ajaxmroitpi.streamlit.app

> This is a hackathon prototype and an AI assistant. It is not an official government service.

## Problem
Many rural, elderly and first-time smartphone users find government portals hard to read and use.

## Features
- Language choice: English, Hindi, Bhojpuri, Awadhi, Braj Bhasha
- Six services: ration card, pension, Aadhaar, health, agriculture, complaints
- Ask by typing or voice
- Listen to answers
- Official website button for each service
- Guest use, limited to 5 questions per session

## How it works
User → Streamlit app → Google Gemini (answers and speech to text) → simple answer → gTTS (read aloud)

## Tech stack
Python, Streamlit, Google Gemini API, gTTS, JSON localization

## Run locally
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
Create a `.env` file containing:
```
GEMINI_API_KEY=your_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

## Deployment
Deployed on Streamlit Community Cloud. The API key is stored in Streamlit Secrets.

## Limitations
- AI answers are not verified. Please confirm them on official websites.
- Bhojpuri, Awadhi and Braj need native-speaker review. Some screen text is in Hindi, and they are read in a Hindi voice.
- Voice recordings and answer text are sent to Google for processing.

## Future work
- More services, such as scholarships, housing schemes, job schemes, and birth and caste certificates
- Verified information from official government sources
- Google and phone login, with conversation history
- More Indian languages
- Testing with rural and elderly users