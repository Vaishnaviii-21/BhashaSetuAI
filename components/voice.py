import hashlib
import os
import streamlit as st
from google import genai
from google.genai import types
from services.translation_service import t

PROMPT = ("Write down exactly what is said, in the same language and its usual "
          "script. Return only those words. If there is no speech, return nothing.")

def voice_question():
    count = st.session_state.get("voice_count", 0)
    audio = st.audio_input(t("voice_label"), key=f"audio_{count}")
    if audio is None:
        return None
    data = audio.getvalue()
    digest = hashlib.md5(data).hexdigest()
    if st.session_state.get("voice_digest") != digest:
        try:
            with st.spinner(t("chat_wait")):
                client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"),
                                      http_options=types.HttpOptions(timeout=30000))
                reply = client.models.generate_content(
                    model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
                    contents=[types.Part.from_bytes(data=data, mime_type="audio/wav"), PROMPT])
        except Exception as error:
            print("Voice error:", error)
            st.error(t("chat_error"))
            return None
        st.session_state["voice_text"] = (reply.text or "").strip()
        st.session_state["voice_digest"] = digest
    text = st.text_area(t("voice_check"), value=st.session_state["voice_text"],
                        max_chars=500, key=f"text_{digest}")
    if st.button(t("voice_send"), key="voice_send", type="primary") and text.strip():
        st.session_state["voice_count"] = count + 1
        return text.strip()
    return None
