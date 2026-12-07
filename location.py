
import requests


def get_ip_location():

    apis = [
        {
            "url": "https://ipapi.co/json/",
            "provider": "ipapi"
        },
        {
            "url": "https://ipwho.is/",
            "provider": "ipwhois"
        }
    ]

    for api in apis:

        try:
            response = requests.get(
                api["url"],
                timeout=10
            )

            response.raise_for_status()

            data = response.json()

            if api["provider"] == "ipapi":

                if data.get("error"):
                    continue

                latitude = data.get("latitude")
                longitude = data.get("longitude")

                country = data.get("country_name")

            else:

                if not data.get("success"):
                    continue

                latitude = data.get("latitude")
                longitude = data.get("longitude")

                country = data.get("country")

            if latitude is None or longitude is None:
                continue

            latitude = float(latitude)
            longitude = float(longitude)

            if not (-90 <= latitude <= 90):
                continue

            if not (-180 <= longitude <= 180):
                continue

            return {
                "ip": data.get("ip"),
                "city": data.get("city"),
                "region": data.get("region"),
                "country": country,
                "latitude": latitude,
                "longitude": longitude
            }

        except (
            requests.exceptions.RequestException,
            ValueError,
            TypeError
        ) as error:

            print(f"{api['provider']} failed: {error}")

    return None
