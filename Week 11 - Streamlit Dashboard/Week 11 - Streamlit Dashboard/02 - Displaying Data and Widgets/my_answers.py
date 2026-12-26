import pandas as pd
import streamlit as st

# question 1
st.header("Question 1 — Device table")
devices = pd.DataFrame({
    "name": ["Router-A", "Switch-B", "Router-C"],
    "type": ["router", "switch", "router"],
    "open_issues": [0, 2, 4],
})

st.dataframe(devices)

# question 2
st.header("Question 2 — Flagged devices")
flagged_count = len(devices[devices["open_issues"] > 0])
st.metric("Flagged devices", flagged_count)

if flagged_count == 0:
    st.success("All systems normal.")
else:
    st.warning(f"{flagged_count} devices needs attention.")

# question 3
st.header("Question 3 — Filter by open issues")
threshold = st.slider("Open issues threshold", 0, 4, 1)
above_threshold = devices[devices["open_issues"] > threshold]

if above_threshold.empty:
    st.warning("No devices are above this threshold.")
else:
    st.dataframe(above_threshold)

# question 4
st.header("Question 4 — Search by device name")
search = st.text_input("Search device name").strip()
name_matches = devices[devices["name"].str.contains(search, case=False, regex=False)]

if name_matches.empty:
    st.warning("No device names match your search.")
else:
    st.dataframe(name_matches)