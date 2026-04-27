import requests

RAPIDAPI_HOST = "booking-com.p.rapidapi.com"

class TravelService:
    def __init__(self, api_key: str) -> None:
        self.headers = {
            "x-rapidapi-host": RAPIDAPI_HOST,
            "x-rapidapi-key": api_key,
        }

    def search_flights(self, origin: str, destination: str, date: str, return_date: str = None):
        url = "https://booking-com.p.rapidapi.com/v1/flights/search"
        params = {
            "from_code": f"{origin}.AIRPORT",
            "to_code": f"{destination}.CITY",
            "depart_date": date,
            "adults": 1,
            "currency": "USD",
            "locale": "en-gb",
            "order_by": "BEST",
            "flight_type": "ROUNDTRIP" if return_date else "ONEWAY",
            "cabin_class": "ECONOMY",
            "page_number": 0,
        }
        if return_date:
            params["return_date"] = return_date
        response = requests.get(url, headers=self.headers, params=params)
        return response.json()

    def get_location_id(self, city_name: str):
        url = "https://booking-com.p.rapidapi.com/v1/hotels/locations"
        params = {
            "name": city_name,
            "locale": "en-gb",
        }
        response = requests.get(url, headers=self.headers, params=params)
        data = response.json()
        if data and len(data) > 0:
            return data[0]["dest_id"], data[0]["dest_type"]
        return None, None

    def get_hotels_by_city(self, city_code: str, pet_friendly: bool = False):
        dest_id, dest_type = self.get_location_id(city_code)
        if dest_id is None:
            return {"error": "City not found"}
        url = "https://booking-com.p.rapidapi.com/v1/hotels/search"
        params = {
            "dest_id": dest_id,
            "dest_type": dest_type,
            "adults_number": 1,
            "order_by": "popularity",
            "units": "metric",
            "room_number": 1,
            "checkout_date": "2026-06-05",
            "checkin_date": "2026-06-01",
            "locale": "en-gb",
            "currency": "USD",
            "filter_by_currency": "USD",
            "page_number": 0,
        }
        if pet_friendly:
            params["categories_filter_ids"] = "facility::4"
        response = requests.get(url, headers=self.headers, params=params)
        return response.json()

    def get_activities(self, lat: float, lon: float, radius: int = 1):
        url = "https://booking-com.p.rapidapi.com/v1/attractions/search"
        params = {
            "latitude": lat,
            "longitude": lon,
            "radius": radius,
        }
        response = requests.get(url, headers=self.headers, params=params)
        return response.json()

    def get_activities_by_city(self, city_code: str, radius: int = 1):
        dest_id, dest_type = self.get_location_id(city_code)
        if dest_id is None:
            return {"error": "City not found"}
        url = "https://booking-com.p.rapidapi.com/v1/attractions/search"
        params = {
            "dest_id": dest_id,
            "locale": "en-gb",
            "currency": "USD",
            "order_by": "trending",
            "start_date": "2026-06-01",
            "end_date": "2026-06-05",
        }
        response = requests.get(url, headers=self.headers, params=params)
        return response.json()

    def get_hotel_offers(self, hotel_ids: list[str], check_in_date: str, adults: int = 1):
        url = "https://booking-com.p.rapidapi.com/v1/hotels/data"
        params = {
            "hotel_id": hotel_ids[0],
            "locale": "en-gb",
        }
        response = requests.get(url, headers=self.headers, params=params)
        return response.json()