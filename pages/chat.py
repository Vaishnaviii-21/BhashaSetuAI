import os
import re
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from components.ui import apply_style
from components.speak import listen_button
from components.voice import voice_question
from navigation import PAGES
from services.translation_service import t

load_dotenv(encoding="utf-8-sig")
LIMIT = 5
LANGUAGES = {"en": "simple English", "hi": "simple Hindi", "bho": "Bhojpuri",
             "awa": "Awadhi", "braj": "Braj Bhasha"}
LINKS = {"ration": "https://nfsa.gov.in", "pension": "https://nsap.nic.in",
         "aadhaar": "https://uidai.gov.in", "health": "https://nha.gov.in",
         "farm": "https://pmkisan.gov.in", "complaint": "https://pgportal.gov.in"}
RULES = """You help people in India understand government services.
Use very simple words, short sentences and numbered steps.
Ask which state the person lives in if it matters.
Never invent fees, deadlines, eligibility or benefits. If unsure, say so.
Do not write any web links. You are not a government service and cannot submit
applications. Never ask for Aadhaar numbers, bank details, passwords or OTPs.
Tell the person to confirm details at the official office or website."""

def ask_gemini(messages, language, topic):
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    contents = [{"role": m["role"], "parts": [{"text": m["text"]}]} for m in messages]
    reply = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=f"{RULES}\nTopic: {topic or 'any'}. Answer in {LANGUAGES[language]}."))
    return re.sub(r"(https?://|www\.)\S+", "", reply.text)

def show():
    apply_style()
    if st.button(t("chat_back"), key="back"):
        st.switch_page(PAGES["home"])
    topic = st.session_state.get("topic")
    language = st.session_state.get("language") or "en"
    st.title(t("svc_" + topic) if topic else t("home_ask"))
    st.warning(t("chat_disclaimer"))
    if topic:
        st.link_button(t("chat_official"), LINKS[topic], use_container_width=True)

    if st.session_state.get("chat_topic", "none") != topic:
        st.session_state["chat_topic"] = topic
        st.session_state["messages"] = []
    messages = st.session_state.setdefault("messages", [])
    used = st.session_state.get("used", 0)
    for number, m in enumerate(messages):
        with st.chat_message("user" if m["role"] == "user" else "assistant"):
            st.markdown(m["text"])
            if m["role"] == "model":
                listen_button(m["text"], number)

    if used >= LIMIT:
        st.info(t("chat_limit"))
        return
    if used >= 3:
        st.info(t("chat_soon"))

    question = None
    if topic and not messages and st.button(t("chat_how"), key="how", use_container_width=True):
        question = f"{t('chat_how')} ({t('svc_' + topic)})"
    spoken = voice_question()
    question = st.chat_input(t("chat_type"), max_chars=500) or spoken or question
    if question:
        new = messages + [{"role": "user", "text": question}]
        try:
            with st.spinner(t("chat_wait")):
                answer = ask_gemini(new, language, topic)
        except Exception as error:
            print("Gemini error:", error)
            st.error(t("chat_error"))
            return
        st.session_state["messages"] = new + [{"role": "model", "text": answer}]
        st.session_state["used"] = used + 1
        st.rerun()

show()
