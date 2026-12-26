from pathlib import Path
from PIL import Image, ImageChops

# Trim the logo's empty border and make its background see-through
logo = Image.open("assets/logo.png").convert("RGBA")
r, g, b, _ = logo.split()
alpha = ImageChops.darker(ImageChops.darker(r, g), b).point(lambda v: 0 if v > 235 else 255)
logo.putalpha(alpha)
logo = logo.crop(alpha.getbbox())
logo.thumbnail((800, 800))
logo.save("assets/logo_small.png")

Path("components/ui.py").write_text('''import streamlit as st

CSS = """<style>
header[data-testid="stHeader"] { display:none; }
[data-testid="stMainBlockContainer"] { padding:1rem 1rem !important; max-width:720px; }
[data-testid="stVerticalBlock"] { gap:0.6rem; }
.logo { display:block; margin:0 auto; max-width:100%; height:28vh;
        max-height:210px; min-height:130px; object-fit:contain; }
.center { text-align:center; font-size:1.125rem; margin:0; }
.bar { background:#0A3323; color:#F5F1E8; border-radius:16px; padding:12px;
       text-align:center; }
.bar b { font-size:1.6rem; display:block; }
.stButton button { min-height:56px; border-radius:14px; width:100%; }
.stButton button p { font-size:1.125rem !important; }
button[kind="primary"], button[data-testid="stBaseButton-primary"] {
    background:#0A3323; border-color:#0A3323; }
button[kind="primary"] p, button[data-testid="stBaseButton-primary"] p {
    color:#F5F1E8 !important; }
[class*="st-key-svc_"] button { min-height:108px; background:#ffffff;
    border:2px solid #A7B89A; border-bottom:5px solid #0A3323; }
[class*="st-key-svc_"] button > div,
[class*="st-key-svc_"] button > div > span { flex-direction:column; gap:4px; }
[class*="st-key-svc_"] [data-testid="stIconEmoji"] {
    font-size:2rem; width:auto; height:auto; line-height:1.2; }
</style>"""

def apply_style():
    st.markdown(CSS, unsafe_allow_html=True)
''', encoding="utf-8")

Path("pages/welcome.py").write_text('''import base64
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
        st.switch_page(PAGES["auth"])

show()
''', encoding="utf-8")

Path("pages/home.py").write_text('''import streamlit as st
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
''', encoding="utf-8")
print("Fit done")