import streamlit as st
from geopy.geocoders import Nominatim
# Nominatim: an open-source geocoding engine powered by OpenStreetMap data that provides address/place search and coordinate lookups.
import folium
# Import to draw markers and lines on the map.
from streamlit_folium import folium_static

st.title("Digital Map ver.2 (Multiple Locations + Polyline)")

places_input = st.text_area(
    "Locations (one per line)\nExample:\nSeoul\nGangnam\nBusan"
)

if st.button("Search"):
    geolocator = Nominatim(user_agent="jy_map_app", timeout=10)
# jy_map_app: "map_app" was used too much, so we needed an unique name for OpenStreetMap to allow access.
    # timeout = 10: [default: 1sec] in case of internet or other issues, we decided to wait longer and give time for the program to work.
  
    places = []
     # places = [p.strip() for p in places_input.split("\n") if p.strip()]

    # Split the text by line, strip whitespace, and store it in places
    for p in places_input.split("\n"):
        if p.strip():
            places.append(p.strip())

    coordinates = []

    for place in places:
        try:
            location = geolocator.geocode(place)
        except:
            st.error(f"{place} Location not found.")
            st.stop()

        if location:
            coordinates.append((location.latitude, location.longitude))
        else:
            st.warning(f"{place} Location not found")

    if coordinates:

        print("cood",coordinates)
        
        m = folium.Map(location=coordinates[0], zoom_start=12)
        # Make a marker pin
        for i, (lat, lon) in enumerate(coordinates):
            folium.Marker(
                [lat, lon],
                popup=f"{places[i]}"
            ).add_to(m)
        # Make a polyline that connects places.
        folium.PolyLine(
                locations=coordinates,
                color="blue",
                weight = 5
            ).add_to(m)

        folium_static(m, width=700, height=500)

    else:
        st.error("No valid locations found.")