import streamlit as st
import pandas as pd
from geopy.geocoders import Nominatim 
# Nominatim: an open-source geocoding engine powered by OpenStreetMap data that provides address/place search and coordinate lookups.

st.title("Digital Map ver.1")

place=st.text_input("Enter a location (e.g., Seoul, Gangnam)")
if st.button("Search"):

    geolocator = Nominatim(user_agent="jy_map_app", timeout=10)
    # jy_map_app: "map_app" was used too much, so we needed an unique name for OpenStreetMap to allow access.
    # timeout = 10: [default: 1sec] in case of internet or other issues, we decided to wait longer and give time for the program to work.
    try:
        location = geolocator.geocode(place)
    except:
        st.error("Location not found.")
        st.stop()

    if location:
        st.success(f"{place} Location found!")

#Flatten into one line for st.map
        df = pd.DataFrame({
            "lat": [location.latitude],
            "lon": [location.longitude]
        })

        st.map(df)

    else:
        st.error("Location not found.")
