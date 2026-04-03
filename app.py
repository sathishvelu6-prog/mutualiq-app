import streamlit as st
import os

st.set_page_config(
    page_title="MutualIQ — Mutual Fund Financial Modelling",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Hide Streamlit default header/footer for clean look
st.markdown("""
    <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        .block-container {
            padding: 0 !important;
            max-width: 100% !important;
        }
    </style>
""", unsafe_allow_html=True)

# Read and display the HTML file
html_file = os.path.join(os.path.dirname(__file__), "mutual_fund_modelling.html")

with open(html_file, "r", encoding="utf-8") as f:
    html_content = f.read()

st.components.v1.html(html_content, height=900, scrolling=True)
