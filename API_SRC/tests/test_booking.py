from API_SRC.api.booking_api import (
    get_all_booking_ids, get_booking_ids_by_name,
    get_booking_ids_by_dates, get_specific_booking, create_booking
)
from API_SRC.models.booking_model import Booking, BookingDates


def test_get_all_booking_ids():
    response = get_all_booking_ids()
    assert response.status_code == 200
    print(response.json())


def test_get_booking_ids_by_name():
    response = get_booking_ids_by_name("sally", "brown")
    assert response.status_code == 200
    print(response.json())


def test_get_booking_ids_by_dates():
    response = get_booking_ids_by_dates("2014-03-13", "2014-05-21")
    assert response.status_code == 200
    print(response.json())


def test_get_specific_booking():
    booking_id = 2
    response = get_specific_booking(booking_id)
    assert response.status_code == 200
    print(response.json())


def test_create_booking():
    booking = Booking(
        firstname="Mr",
        lastname="Superman",
        totalprice=10101,
        depositpaid=True,
        bookingdates=BookingDates(checkin="2018-01-01", checkout="2019-01-01"),
        additionalneeds=["Breakfast", "Laundry"]
    )
    response = create_booking(booking.__dict__)
    assert response.status_code in [200, 201]
    print(response.json())
