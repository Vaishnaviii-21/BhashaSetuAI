import io
import re
import streamlit as st
from gtts import gTTS
from services.translation_service import t

@st.cache_data(show_spinner=False, max_entries=50)
def make_audio(text, language):
    clean = re.sub(r"[*_#`>]", "", text)
    sound = io.BytesIO()
    gTTS(clean, lang=language, tld="co.in").write_to_fp(sound)
    return sound.getvalue()

def listen_button(text, number):
    if not st.button(t("listen_label"), key=f"listen_{number}", icon="🔊"):
        return
    language = st.session_state.get("language") or "en"
    if language in ("bho", "awa", "braj"):
        st.caption(t("listen_hindi"))
    try:
        with st.spinner(t("chat_wait")):
            audio = make_audio(text, "en" if language == "en" else "hi")
        st.audio(audio, format="audio/mp3", autoplay=True)
    except Exception as error:
        print("Listen error:", error)
        st.error(t("chat_error"))
