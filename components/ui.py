import streamlit as st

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
