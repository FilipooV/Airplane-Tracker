import os
import requests
import json
from dotenv import load_dotenv


BASE_URL = "http://api.aviationstack.com/v1/flights"


def get_api_key() -> str:
    load_dotenv()
    api_key = os.getenv("AVIATIONSTACK_API_KEY")
    if not api_key:
        raise ValueError("Brak klucza AVIATIONSTACK_API_KEY w pliku .env")
    return api_key
def fetch_flight(flight_iata:str, api_key: str) -> dict | None:
    params = {
        "access_key": api_key,
        "flight_iata": flight_iata,
    }
    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("Błąd połaczenia z API", error)
        return None

def parse_flight(raw_data: dict) -> dict | None:
    flights = raw_data.get("data") or []
    if not flights:
        return None

    flight = flights[0]
    departure = flight.get("departure") or {}
    arrival = flight.get("arrival") or {}
    airline = flight.get("airline") or {}
    flight_details = flight.get("flight") or {}

    return {
         "flight_number": flight_details.get("iata") or "Brak danych",
        "airline": airline.get("name") or "Brak danych",
        "status": flight.get("flight_status") or "Brak danych",
        "dep_airport": departure.get("airport") or "Brak danych",
        "dep_iata": departure.get("iata") or "---",
        "arr_airport": arrival.get("airport") or "Brak danych",
        "arr_iata": arrival.get("iata") or "---",
        "arr_time": arrival.get("estimated") or arrival.get("scheduled") or "Brak danych",
        "live": flight.get("live"),
    }

def display_flight(info: dict | None) -> None:
    if not info:
        print("Nie znaleziono lotu")
        return

    print(f"Lot:     {info['flight_number']} ({info['airline']})")
    print(f"Status:  {info['status']}")
    print(f"Trasa:   {info['dep_airport']} ({info['dep_iata']}) -> {info['arr_airport']} ({info['arr_iata']})")
    print(f"Przylot: {info['arr_time']}")

    live = info.get("live")
    if live:
        lat = live.get("latitude")
        lon = live.get("longitude")
        alt = live.get("altitude")
        speed = live.get("speed_horizontal")
        print(f"Pozycja: {lat}, {lon} | Wysokość: {alt} m | Prędkość: {speed} km/h")
        print(f"Mapa:    https://www.google.com/maps?q={lat},{lon}")
    else:
        print("Pozycja: brak danych GPS na żywo")


def main() -> None:
    api_key = get_api_key()
    flight_number = input("Podaj numer lotu: ").strip().upper()

    if not flight_number:
        print("Nie podano numer lotu.")
        return
    raw_data = fetch_flight(flight_number, api_key)
    if not raw_data:
        return
    
    flight_info = parse_flight(raw_data)
    display_flight(flight_info)

if __name__ == "__main__":
    main()