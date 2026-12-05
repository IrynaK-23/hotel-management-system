import pytest
import hotel_core


def prepare_booking():
    hotel = hotel_core.Hotel()
    guest = hotel.addGuest("Test Guest", "0501234567")
    booking = hotel.createBooking(
        guest, 101, "2026-12-10", "2026-12-14"
    )
    return hotel, booking


def test_created_status():
    hotel, booking = prepare_booking()
    assert hotel.getBookings()[0].getStatusName() == "Created"


def test_confirm_booking():
    hotel, booking = prepare_booking()
    hotel.changeBookingStatus(booking, "Confirmed")
    assert hotel.getBookings()[0].getStatusName() == "Confirmed"


def test_check_in():
    hotel, booking = prepare_booking()
    hotel.changeBookingStatus(booking, "Confirmed")
    hotel.changeBookingStatus(booking, "CheckedIn")
    assert hotel.getBookings()[0].getStatusName() == "CheckedIn"


def test_check_out():
    hotel, booking = prepare_booking()
    hotel.changeBookingStatus(booking, "Confirmed")
    hotel.changeBookingStatus(booking, "CheckedIn")
    hotel.changeBookingStatus(booking, "CheckedOut")
    assert hotel.getBookings()[0].getStatusName() == "CheckedOut"


def test_invalid_transition():
    hotel, booking = prepare_booking()
    with pytest.raises((RuntimeError, ValueError)):
        hotel.changeBookingStatus(booking, "CheckedOut")
    assert hotel.getBookings()[0].getStatusName() == "Created"


def test_early_cancellation():
    hotel, booking = prepare_booking()
    fee = hotel.cancelBooking(booking, "2026-12-07")
    assert fee == 0
    assert hotel.getBookings()[0].getStatusName() == "Cancelled"


def test_late_cancellation():
    hotel, booking = prepare_booking()
    fee = hotel.cancelBooking(booking, "2026-12-09")
    assert fee == pytest.approx(1200)
    assert hotel.getBookings()[0].getStatusName() == "Cancelled"
    assert hotel.getBookings()[0].getCancellationFee() == pytest.approx(1200)


def test_room_after_cancellation():
    hotel, booking = prepare_booking()
    hotel.cancelBooking(booking, "2026-12-07")
    assert hotel.isRoomAvailable(
        101, "2026-12-10", "2026-12-14"
    )
