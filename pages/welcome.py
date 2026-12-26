"""Welcome screen: language selection."""

import streamlit as st

from navigation import PAGES
from services.translation_service import t, get_language_options

_CSS = """
<style>
div[class*="st-key-lang_"] div[data-testid="stButton"] > button,
div.st-key-welcome_continue div[data-testid="stButton"] > button {
    width: 100%;
    min-height: 58px;
    border-radius: 12px;
    font-weight: 600;
}
div[class*="st-key-lang_"] div[data-testid="stButton"] > button {
    background-color: #ffffff;
    color: #0A3323;
    border: 2px solid #A7B89A;
}
div.st-key-welcome_continue div[data-testid="stButton"] > button {
    background-color: #0A3323;
    color: #F5F1E8;
    border: 2px solid #0A3323;
}
div[data-testid="stButton"] > button p {
    color: inherit !important;
    font-size: 1.125rem !important;
}
div[data-testid="stButton"] > button:focus-visible {
    outline: 3px solid #0D1B2A;
    outline-offset: 2px;
}
</style>
"""


def show():
    st.markdown(_CSS, unsafe_allow_html=True)

    current = st.session_state.get("language") or "en"

    # Highlight the selected language
    st.markdown(
        f"<style>div.st-key-lang_{current} div[data-testid='stButton'] > button "
        "{background-color:#EEF3EC; border:3px solid #0A3323;}</style>",
        unsafe_allow_html=True,
    )

    st.title(t("app_name"))
    st.write(t("welcome_subheading"))

    for option in get_language_options():
        code = option["code"]
        label = option["label"]
        if code == current:
            label = f"✓ {label}"

        if st.button(label, key=f"lang_{code}", use_container_width=True):
            st.session_state["language"] = code
            st.rerun()

    st.divider()

    if st.button(t("login_continue"), key="welcome_continue", use_container_width=True):
        st.session_state["language_chosen"] = True
        st.switch_page(PAGES["auth"])


show()