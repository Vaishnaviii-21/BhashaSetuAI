from pathlib import Path

Path("components/ui.py").write_text(r'''import base64
import html
import streamlit as st

BRIDGE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 90">
<circle cx="160" cy="22" r="14" fill="#E07A5F"/>
<path d="M10 70 Q160 5 310 70" fill="none" stroke="#F5F1E8" stroke-width="6"/>
<path d="M10 70 H310" stroke="#F5F1E8" stroke-width="8"/>
<path d="M60 51V70 M110 41V70 M160 38V70 M210 41V70 M260 51V70"
 stroke="#A7B89A" stroke-width="4"/>
<path d="M10 84 Q35 76 60 84 T110 84 T160 84 T210 84 T260 84 T310 84"
 fill="none" stroke="#A7B89A" stroke-width="3"/></svg>"""

CSS = """
<style>
.hero { background:#0A3323; border-radius:24px; padding:24px 20px;
        text-align:center; margin-bottom:16px; }
.hero img { width:100%; max-width:320px; }
.hero h1 { color:#F5F1E8 !important; margin:8px 0; padding:0; }
.hero p { color:#F5F1E8; font-size:1.2rem; margin:0; }
.stButton button { min-height:56px; border-radius:16px; }
.stButton button p { font-size:1.125rem !important; }
button[kind="primary"], button[data-testid="stBaseButton-primary"] {
    background:#0A3323; border-color:#0A3323; }
button[kind="primary"] p, button[data-testid="stBaseButton-primary"] p {
    color:#F5F1E8 !important; }
[class*="st-key-svc_"] button { min-height:140px; background:#ffffff;
    border:2px solid #A7B89A; border-bottom:6px solid #0A3323; }
[class*="st-key-svc_"] button > div,
[class*="st-key-svc_"] button > div > span { flex-direction:column; gap:8px; }
[class*="st-key-svc_"] [data-testid="stIconEmoji"] {
    font-size:2.8rem; width:auto; height:auto; line-height:1.2; }
[class*="st-key-svc_"] button p { color:#0D1B2A; font-weight:600; }
</style>
"""

def apply_style():
    st.markdown(CSS, unsafe_allow_html=True)

def hero(title, subtitle):
    picture = base64.b64encode(BRIDGE.encode()).decode()
    st.markdown(
        f'<div class="hero"><img alt="" src="data:image/svg+xml;base64,{picture}">'
        f"<h1>{html.escape(title)}</h1><p>{html.escape(subtitle)}</p></div>",
        unsafe_allow_html=True)
''', encoding="utf-8")

def change(file, old, new):
    path = Path(file)
    text = path.read_text(encoding="utf-8-sig")
    if new in text:
        return
    if old not in text:
        print("Could not update", file)
        return
    text = text.replace(old, new)
    line = "from components.ui import apply_style, hero\n"
    text = text.replace("from components.ui import apply_style\n", line)
    if line not in text:
        text = text.replace("import streamlit as st\n", "import streamlit as st\n" + line)
    path.write_text(text, encoding="utf-8")

change("pages/welcome.py",
       '    st.title(t("app_name"))\n    st.write(t("welcome_subheading"))\n',
       '    apply_style()\n    hero(t("app_name"), t("welcome_subheading"))\n')
change("pages/home.py",
       '    st.title(t("app_name"))\n    st.subheader(t("home_question"))\n',
       '    hero(t("app_name"), t("home_question"))\n')
print("Design done")