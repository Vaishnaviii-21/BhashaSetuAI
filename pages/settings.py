"""
Settings Page
Phase 7: Full UI built here. Account linking wired in Stage 2.
"""

import streamlit as st
from services.translation_service import t


def show():
    st.title(t("settings_heading"))
    st.caption("Phase 7 — coming soon")


show()
