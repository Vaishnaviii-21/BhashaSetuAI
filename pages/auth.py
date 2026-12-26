"""Login screen (layout only; real sign-in comes later)."""

import streamlit as st
from components.ui import apply_style

from navigation import PAGES
from services.translation_service import t


def show():
    apply_style()
    st.title(t("auth_heading"))

    if st.button(t("login_google"), key="login_google", use_container_width=True):
        st.info(t("login_not_ready"))

    st.divider()
    st.text_input(t("login_phone"), placeholder="+91", disabled=True)
    if st.button(t("login_otp"), key="login_otp", use_container_width=True):
        st.info(t("login_not_ready"))

    st.divider()
    if st.button(t("login_skip"), key="login_skip", type="primary",
                 use_container_width=True):
        st.session_state["is_guest"] = True
        st.switch_page(PAGES["home"])


show()