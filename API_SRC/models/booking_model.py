from dataclasses import dataclass


@dataclass
class BookingDates:
    checkin: str
    checkout: str


@dataclass
class Booking:
    firstname: str
    lastname: str
    totalprice: int
    depositpaid: bool
    bookingdates: BookingDates
    additionalneeds: list
