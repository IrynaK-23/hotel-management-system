import pytest
import hotel_core


def test_add_guest():
    hotel = hotel_core.Hotel()
    guest_id = hotel.addGuest("Test Guest", "0501234567")
    assert guest_id == 1
    assert len(hotel.getGuests()) == 1


def test_create_booking():
    hotel = hotel_core.Hotel()
    guest = hotel.addGuest("Test Guest", "0501234567")
    booking = hotel.createBooking(
        guest, 101, "2026-12-10", "2026-12-14"
    )
    assert booking == 1
    assert len(hotel.getBookings()) == 1


def test_room_available():
    hotel = hotel_core.Hotel()
    assert hotel.isRoomAvailable(
        101, "2026-12-10", "2026-12-14"
    )


def test_room_occupied():
    hotel = hotel_core.Hotel()
    guest = hotel.addGuest("Test Guest", "0501234567")
    hotel.createBooking(
        guest, 101, "2026-12-10", "2026-12-14"
    )
    assert not hotel.isRoomAvailable(
        101, "2026-12-11", "2026-12-13"
    )


def test_double_booking():
    hotel = hotel_core.Hotel()
    guest = hotel.addGuest("Test Guest", "0501234567")
    hotel.createBooking(
        guest, 101, "2026-12-10", "2026-12-14"
    )
    with pytest.raises((RuntimeError, ValueError)):
        hotel.createBooking(
            guest, 101, "2026-12-11", "2026-12-13"
        )


def test_next_booking():
    hotel = hotel_core.Hotel()
    guest = hotel.addGuest("Test Guest", "0501234567")
    hotel.createBooking(
        guest, 101, "2026-12-10", "2026-12-14"
    )
    assert hotel.isRoomAvailable(
        101, "2026-12-14", "2026-12-16"
    )
