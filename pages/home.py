import streamlit as st

from components.ui import apply_style
from navigation import PAGES
from services.translation_service import t

SERVICES = [("ration", "🌾"), ("pension", "👵"), ("aadhaar", "🪪"),
            ("health", "🏥"), ("farm", "🚜"), ("complaint", "📝")]

def open_chat(topic):
    st.session_state["topic"] = topic
    st.switch_page(PAGES["chat"])

def show():
    apply_style()
    st.title(t("app_name"))
    st.subheader(t("home_question"))

    if st.button(t("home_ask"), key="ask", type="primary", icon="💬",
                 use_container_width=True):
        open_chat(None)

    columns = st.columns(2)
    for number, (name, icon) in enumerate(SERVICES):
        with columns[number % 2]:
            if st.button(t("svc_" + name), key="svc_" + name, icon=icon,
                         use_container_width=True):
                open_chat(name)

    st.divider()
    if st.button(t("home_language"), key="change_language", icon="🌐",
                 use_container_width=True):
        st.switch_page(PAGES["welcome"])

show()
