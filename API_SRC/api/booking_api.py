from API_SRC.api.api_client import APIClient
from API_SRC.endpoints.endpoints import BASE_BOOKING


def get_all_booking_ids():
    return APIClient.get(BASE_BOOKING)


def get_booking_ids_by_name(firstname, lastname):
    params = {"firstname": firstname, "lastname": lastname}
    return APIClient.get(BASE_BOOKING, params=params)


def get_booking_ids_by_dates(checkin, checkout):
    params = {"checkin": checkin, "checkout": checkout}
    return APIClient.get(BASE_BOOKING, params=params)


def get_specific_booking(booking_id):
    return APIClient.get(f"{BASE_BOOKING}/{booking_id}")


def create_booking(payload):
    return APIClient.post(BASE_BOOKING, json=payload)
