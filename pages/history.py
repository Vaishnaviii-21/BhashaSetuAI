"""
Conversation History Page
Phase 8: Full UI built here. Firestore wired in Stage 2.
"""

import streamlit as st
from services.translation_service import t


def show():
    st.title(t("history_heading"))
    st.caption("Phase 8 — coming soon")


show()
