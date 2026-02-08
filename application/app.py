import inspect

if not hasattr(inspect, 'getargspec'):
    inspect.getargspec = inspect.getfullargspec

import streamlit as st

from utils.streamlit_utils import hide_icons, hide_sidebar, remove_whitespaces
from streamlit_extras.switch_page_button import switch_page

st.set_page_config(layout="wide", initial_sidebar_state="collapsed")
hide_icons()
hide_sidebar()
remove_whitespaces()


st.title("Certificate Validation System")
st.write("")
st.subheader("Select Your Role")

from pathlib import Path

# ... (header content remains)

col1, col2 = st.columns(2)
with col1:
    clicked_institute = st.button("Generate Certificate")

with col2:
    clicked_verifier = st.button("Verify Certificate")

if clicked_institute:
    switch_page('institute')
elif clicked_verifier:
    switch_page('verifier')
