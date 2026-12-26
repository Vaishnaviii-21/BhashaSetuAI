import streamlit as st

CSS = """
<style>
.stButton button { min-height: 56px; border-radius: 12px; }
.stButton button p { font-size: 1.125rem !important; }
button[kind="primary"], button[data-testid="stBaseButton-primary"] {
    background-color: #0A3323; border-color: #0A3323;
}
button[kind="primary"] p, button[data-testid="stBaseButton-primary"] p {
    color: #F5F1E8 !important;
}
</style>
"""

def apply_style():
    st.markdown(CSS, unsafe_allow_html=True)
