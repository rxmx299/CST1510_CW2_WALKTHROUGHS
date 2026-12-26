import streamlit as st

st.title("Second page")
st.write("Visits counted on the home page:", st.session_state.get("visits", 0))