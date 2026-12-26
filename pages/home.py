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
    st.markdown(f'<div class="bar"><b>{t("app_name")}</b>{t("home_question")}</div>',
                unsafe_allow_html=True)
    if st.button(t("home_ask"), key="ask", type="primary", icon="💬",
                 use_container_width=True):
        open_chat(None)
    columns = st.columns(3)
    for number, (name, icon) in enumerate(SERVICES):
        if columns[number % 3].button(t("svc_" + name), key="svc_" + name, icon=icon,
                                      use_container_width=True):
            open_chat(name)
    if st.button(t("home_language"), key="change_language", icon="🌐",
                 use_container_width=True):
        st.switch_page(PAGES["welcome"])

show()
