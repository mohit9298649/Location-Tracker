
import folium
import html


def create_location_map(
    location_data,
    tile_provider="Esri Street Map"
):

    latitude = float(location_data["latitude"])
    longitude = float(location_data["longitude"])

    city = html.escape(
        str(location_data.get("city") or "Unknown")
    )

    country = html.escape(
        str(location_data.get("country") or "Unknown")
    )

    # Create map without default tiles
    location_map = folium.Map(
        location=[latitude, longitude],
        zoom_start=12,
        tiles=None,
        control_scale=True
    )

    # Esri tile providers
    providers = {
        "Esri Street Map": {
            "url": (
                "https://server.arcgisonline.com/ArcGIS/rest/"
                "services/World_Street_Map/MapServer/tile/"
                "{z}/{y}/{x}"
            ),
            "attribution": (
                "Tiles &copy; Esri"
            )
        },

        "Esri Satellite": {
            "url": (
                "https://server.arcgisonline.com/ArcGIS/rest/"
                "services/World_Imagery/MapServer/tile/"
                "{z}/{y}/{x}"
            ),
            "attribution": (
                "Tiles &copy; Esri"
            )
        }
    }

    # Add selected map layer
    selected = providers.get(tile_provider)

    if selected:

        folium.TileLayer(
            tiles=selected["url"],
            attr=selected["attribution"],
            name=tile_provider,
            overlay=False,
            control=False
        ).add_to(location_map)

    # Location popup
    popup_html = f"""
    <div style="width:220px">
        <h4>Current Location</h4>
        <b>City:</b> {city}<br>
        <b>Country:</b> {country}<br>
        <b>Latitude:</b> {latitude}<br>
        <b>Longitude:</b> {longitude}
    </div>
    """

    # Location marker
    folium.Marker(
        location=[latitude, longitude],
        popup=folium.Popup(
            popup_html,
            max_width=300
        ),
        tooltip="Your approximate location",
        icon=folium.Icon(
            color="red",
            icon="map-marker",
            prefix="fa"
        )
    ).add_to(location_map)

    # Reference circle
    folium.Circle(
        location=[latitude, longitude],
        radius=500,
        color="blue",
        fill=True,
        fill_opacity=0.15,
        tooltip="500 meter reference radius"
    ).add_to(location_map)

    return location_map
