"""session_guard.py - the login check, written ONCE and imported by every protected page.
(In the CW2 project this is app_model/session.py.)"""

import streamlit as st


def require_login():
    """Stop the page here unless the visitor is logged in."""
    if not st.session_state.get("logged_in", False):
        st.warning("Please log in first: go to the Home page and log in.")
        st.stop()
