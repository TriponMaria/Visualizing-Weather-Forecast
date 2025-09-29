from backend import get_data
from PIL import Image
import streamlit as st
import plotly.express as px

# Add title, text input box, slider, select box and subheader widgets
st.title("Weather forecast for the next days")
place = st.text_input(label="Place", placeholder="City name...")
nr_of_days = st.slider(label="Forecast Days", min_value=1, max_value=5,
                       help="Select the number of forecasted days")
option = st.selectbox(label="Select data to view", options=("Temperature", "Sky"))

#print(option)

if place:
    data = get_data(place, nr_of_days)
    st.subheader(f"The {option} for the next {nr_of_days} days in {place}.")
    dates = [d["dt_txt"] for d in data]
    try:
        if option == "Temperature":
            temp_data = [d["main"]["temp"] - 273.15 for d in data]
            # print(temp_data)

            #Create a temperature plot
            figure = px.line(x=dates, y=temp_data, labels={"x":"Dates", "y":"Temperatures °C"})
            st.plotly_chart(figure)
        elif option == "Sky":
            sky_images_paths = []
            for d in data:
                sky_images_paths.append(f"images/{d["weather"][0]['main'].lower()}.png")

            cols_per_row = 6
            for i in range(0, len(sky_images_paths), cols_per_row):
                row_sky_images_paths = sky_images_paths[i:i+cols_per_row]
                row_dates = dates[i:i+cols_per_row]
                columns = st.columns(cols_per_row)

                for col, path, date in zip(columns, row_sky_images_paths, row_dates):
                    img = Image.open(path)
                    with col:
                        st.image(img, caption=f"{date}", width=110)

    except KeyError:
        print("You entered a non-existing city.")


