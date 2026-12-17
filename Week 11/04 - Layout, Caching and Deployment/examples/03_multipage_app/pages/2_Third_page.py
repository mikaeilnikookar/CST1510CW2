"""
pages/2_Third_page.py - MY TURN: a third page. The "2_" puts it after the second page in the menu.
"""

import streamlit as st

st.set_page_config(page_title="Third page")
st.title("Third page")
st.write("Visits so far:", st.session_state.get("visits", 0))
