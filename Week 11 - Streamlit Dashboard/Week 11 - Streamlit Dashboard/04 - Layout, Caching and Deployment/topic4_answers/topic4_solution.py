import time

import pandas as pd
import streamlit as st

# Question 1b: Set the browser tab title.
st.set_page_config(page_title="Device Dashboard")
st.title("Device Dashboard")


# Question 2: Cache the data load.
@st.cache_data
def load_devices():
    time.sleep(1)
    return pd.DataFrame({
        "name": ["Router-A", "Switch-B", "Router-C"],
        "type": ["router", "switch", "router"],
        "open_issues": [0, 2, 4],
    })


devices = load_devices()

# Challenge: Put the filter in the sidebar.
options = ["all"] + sorted(devices["type"].unique())
chosen_type = st.sidebar.selectbox("Device type", options)

if chosen_type == "all":
    shown_devices = devices
else:
    shown_devices = devices[devices["type"] == chosen_type]

# Question 1: Show two metrics side by side.
left, right = st.columns(2)
left.metric("Devices shown", len(shown_devices))
flagged_count = len(shown_devices[shown_devices["open_issues"] > 0])
right.metric("Devices with issues", flagged_count)

# Question 1b: Plot the numeric column.
chart_data = shown_devices.set_index("name")[["open_issues"]]
st.bar_chart(chart_data)

# Question 1c: Use different keys for buttons with the same label.
st.button("Click me", key="click_left")
st.button("Click me", key="click_right")

# Question 5: Store the count so the other pages can read it.
if "visits" not in st.session_state:
    st.session_state["visits"] = 0

if st.button("Count a visit"):
    st.session_state["visits"] += 1

st.write("Visits counted:", st.session_state["visits"])