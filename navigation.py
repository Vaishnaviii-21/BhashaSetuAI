"""
navigation.py
─────────────
Holds the shared page registry (_PAGES) and the dev-mode flag (_IS_DEV).

This module renders NOTHING on import. It exists solely so that pages
can call st.switch_page with the canonical st.Page objects without
importing app.py (which would re-execute the entire entry-point script).

Usage from any page:
    from navigation import PAGES
    st.switch_page(PAGES["home"])
"""

import os
import streamlit as st

# design_preview is registered only when BHASHA_ENV is explicitly "development".
# Unset, empty, or any other value excludes the page.
IS_DEV: bool = os.environ.get("BHASHA_ENV") == "development"

PAGES: dict[str, st.Page] = {
    "welcome":  st.Page("pages/welcome.py",  title="Welcome",  icon="🌿", url_path="welcome"),
    "auth":     st.Page("pages/auth.py",     title="Sign In",  icon="🔑", url_path="auth"),
    "home":     st.Page("pages/home.py",     title="Home",     icon="🏠", url_path="home"),
    "chat":     st.Page("pages/chat.py",     title="Chat",     icon="💬", url_path="chat"),
    "history":  st.Page("pages/history.py",  title="History",  icon="📋", url_path="history"),
    "settings": st.Page("pages/settings.py", title="Settings", icon="⚙️", url_path="settings"),
}

if IS_DEV:
    PAGES["design_preview"] = st.Page(
        "pages/design_preview.py",
        title="Design Preview",
        icon="🎨",
        url_path="design_preview",
    )
