import streamlit as st

# Add title, text input box, slider, select box and subheader widgets

st.title("Weather forecast for the next days")
place = st.text_input(label="Place", placeholder="City name...")
nr_of_days = st.slider(label="Forecast Days", min_value=1, max_value=5,
                       help="Select the number of forecasted days")
option = st.selectbox(label="Select data to view", options=["Temperature", "Sky"])

