import streamlit as st

st.title("Ops Console")
st.write("This app monitors real repository data.")

st.title("Widgets - text_input, Button, slider usage")
name = st.text_input("Your name: ")

if st.button("Scan Now"):
    st.write("Scanning...")

st.slider("Slider",10, 65, 10, 20)