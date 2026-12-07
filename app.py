
import streamlit as st
import streamlit.components.v1 as components

from location import get_ip_location
from map_utils import create_location_map


# Page configuration
st.set_page_config(
    page_title="Location Tracker",
    page_icon="📍",
    layout="wide"
)

# Dashboard heading
st.title("📍 Location Tracker")

st.write(
    "Track and visualize approximate geographical coordinates."
)

# Sidebar settings
st.sidebar.header("Settings")


tile_provider = st.sidebar.selectbox(
    "Select Map Style",
    [
        "Esri Street Map",
        "Esri Satellite",
        "No basemap (marker only)"
    ]
)


# Detect location
if st.button("Detect My Location"):

    with st.spinner("Fetching location..."):

        location = get_ip_location()

        if location:
            st.session_state["location"] = location
            st.success("Location detected successfully!")

        else:
            st.error("Unable to retrieve location.")


# Retrieve saved location
location = st.session_state.get("location")


if location:

    st.subheader("Location Information")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "City",
        location.get("city") or "Unknown"
    )

    col2.metric(
        "Country",
        location.get("country") or "Unknown"
    )

    col3.metric(
        "Latitude",
        round(float(location["latitude"]), 5)
    )

    st.write(
        "Longitude:",
        round(float(location["longitude"]), 5)
    )

    # Generate Folium map
    location_map = create_location_map(
        location,
        tile_provider
    )

    # Convert Folium map into HTML
    map_html = location_map.get_root().render()

    # Display map without streamlit-folium
    st.subheader("Interactive Location Map")

    components.html(
        map_html,
        height=550,
        scrolling=False
    )

else:

    st.info(
        "Click Detect My Location to display your location."
    )


st.caption(
    "IP-based location is approximate and may not represent "
    "your actual GPS position."
)
