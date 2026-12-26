"""
Bhasha Setu AI — entry point.

Routing model
─────────────
st.navigation(pages, position="hidden") registers all pages and returns the
one st.Page that matches the current URL. .run() is called once, on that
return value only.

Navigation between pages is done with st.switch_page(PAGES["key"]) from
navigation.py. No page may import app.py.

First-visit redirect
─────────────────────
If language_chosen is False and the current page is not welcome, we call
st.switch_page(PAGES["welcome"]) before .run(). The check against the
welcome page object prevents a redirect loop.
"""

import os
import streamlit as st
from dotenv import load_dotenv

from navigation import PAGES, IS_DEV  # noqa: F401 — IS_DEV re-exported for tests

load_dotenv()

# ── Page configuration ────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Bhasha Setu AI",
    page_icon="🌿",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── Inject shared CSS ─────────────────────────────────────────────────────────

_CSS_PATH = os.path.join(os.path.dirname(__file__), "assets", "styles.css")

with open(_CSS_PATH, encoding="utf-8") as _f:
    st.markdown(f"<style>{_f.read()}</style>", unsafe_allow_html=True)

# ── Session state defaults ────────────────────────────────────────────────────

if "language" not in st.session_state:
    st.session_state["language"] = None

if "language_chosen" not in st.session_state:
    st.session_state["language_chosen"] = False

if "user" not in st.session_state:
    st.session_state["user"] = None

if "chat_messages" not in st.session_state:
    st.session_state["chat_messages"] = []

if "guest_message_count" not in st.session_state:
    st.session_state["guest_message_count"] = 0

# ── Navigation ────────────────────────────────────────────────────────────────

current_page = st.navigation(list(PAGES.values()), position="hidden")

# ── First-visit redirect ──────────────────────────────────────────────────────

if not st.session_state["language_chosen"] and current_page != PAGES["welcome"]:
    st.switch_page(PAGES["welcome"])

# ── Run ───────────────────────────────────────────────────────────────────────

current_page.run()
