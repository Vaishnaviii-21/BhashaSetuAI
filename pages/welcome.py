import base64
from pathlib import Path
import streamlit as st
from components.ui import apply_style
from navigation import PAGES
from services.translation_service import t, get_language_options

def show():
    apply_style()
    current = st.session_state.get("language") or "en"
    picture = base64.b64encode(Path("assets/logo_small.png").read_bytes()).decode()
    st.markdown(f'<img class="logo" alt="Bhasha Setu AI" src="data:image/png;base64,{picture}">'
                f'<p class="center">{t("welcome_subheading")}</p>', unsafe_allow_html=True)
    st.markdown(f"<style>.st-key-lang_{current} button "
                "{background:#EEF3EC; border:3px solid #0A3323;}</style>",
                unsafe_allow_html=True)
    columns = st.columns(2)
    for number, option in enumerate(get_language_options()):
        code = option["code"]
        label = ("✓ " if code == current else "") + option["label"]
        if columns[number % 2].button(label, key=f"lang_{code}", use_container_width=True):
            st.session_state["language"] = code
            st.rerun()
    if st.button(t("login_continue"), key="welcome_continue", type="primary",
                 use_container_width=True):
        st.session_state["language_chosen"] = True
        st.switch_page(PAGES["home"])

show()
