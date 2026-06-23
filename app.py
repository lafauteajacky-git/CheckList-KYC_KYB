from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="KYC / KYB - Qualification",
    page_icon=":page_facing_up:",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).parent
HTML_FILE = ROOT / "index.html"


@st.cache_data(show_spinner=False)
def load_html() -> str:
    return HTML_FILE.read_text(encoding="utf-8")


st.title("KYC / KYB")
st.caption("Qualification du dossier & collecte documentaire")

if not HTML_FILE.exists():
    st.error("Le fichier index.html est introuvable dans le depot.")
    st.stop()

with st.sidebar:
    st.subheader("Prototype")
    st.write("Cette application charge la demo HTML du projet.")
    with open(HTML_FILE, "rb") as html_file:
        st.download_button(
            "Telecharger le HTML",
            data=html_file,
            file_name="index.html",
            mime="text/html",
        )

try:
    components.html(load_html(), height=2400, scrolling=True)
except Exception as error:
    st.error("Le rendu HTML embarque a echoue dans cet environnement Streamlit.")
    st.exception(error)
