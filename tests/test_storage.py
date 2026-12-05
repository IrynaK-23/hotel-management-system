import pytest
import hotel_core
import storage


def test_save_guest(tmp_path, monkeypatch):
    monkeypatch.setattr(
        storage, "DATA_FILE", tmp_path / "test.json"
    )

    hotel = hotel_core.Hotel()
    hotel.addGuest("Test Guest", "0501234567")
    storage.save_data(hotel)

    restored = hotel_core.Hotel()
    storage.load_data(restored)

    assert len(restored.getGuests()) == 1
    assert restored.getGuests()[0].getName() == "Test Guest"


def test_save_booking(tmp_path, monkeypatch):
    monkeypatch.setattr(
        storage, "DATA_FILE", tmp_path / "test.json"
    )

    hotel = hotel_core.Hotel()
    guest = hotel.addGuest("Test Guest", "0501234567")
    hotel.createBooking(
        guest, 101, "2026-12-10", "2026-12-14"
    )
    storage.save_data(hotel)

    restored = hotel_core.Hotel()
    storage.load_data(restored)

    assert len(restored.getBookings()) == 1
    assert restored.getBookings()[0].getRoomNumber() == 101


def test_save_status(tmp_path, monkeypatch):
    monkeypatch.setattr(
        storage, "DATA_FILE", tmp_path / "test.json"
    )

    hotel = hotel_core.Hotel()
    guest = hotel.addGuest("Test Guest", "0501234567")
    booking = hotel.createBooking(
        guest, 101, "2026-12-10", "2026-12-14"
    )
    hotel.changeBookingStatus(booking, "Confirmed")
    storage.save_data(hotel)

    restored = hotel_core.Hotel()
    storage.load_data(restored)

    assert restored.getBookings()[0].getStatusName() == "Confirmed"


def test_save_fee(tmp_path, monkeypatch):
    monkeypatch.setattr(
        storage, "DATA_FILE", tmp_path / "test.json"
    )

    hotel = hotel_core.Hotel()
    guest = hotel.addGuest("Test Guest", "0501234567")
    booking = hotel.createBooking(
        guest, 101, "2026-12-10", "2026-12-14"
    )
    hotel.cancelBooking(booking, "2026-12-09")
    storage.save_data(hotel)

    restored = hotel_core.Hotel()
    storage.load_data(restored)

    assert restored.getBookings()[0].getStatusName() == "Cancelled"
    assert restored.getBookings()[0].getCancellationFee() == pytest.approx(1200)
