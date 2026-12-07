
from geopy.distance import geodesic


def check_geofence(
    current_lat,
    current_lon,
    center_lat,
    center_lon,
    radius_meters
):

    current_location = (
        float(current_lat),
        float(current_lon)
    )

    center_location = (
        float(center_lat),
        float(center_lon)
    )

    distance = geodesic(
        current_location,
        center_location
    ).meters

    inside = distance <= radius_meters

    return {
        "inside": inside,
        "distance_meters": round(distance, 2),
        "radius_meters": radius_meters
    }
