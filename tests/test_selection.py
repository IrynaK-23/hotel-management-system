import pytest
import hotel_core


def test_best_room():
    hotel = hotel_core.Hotel()
    room = hotel.findBestRoom(
        2, "Standard", "2026-12-10", "2026-12-14"
    )
    assert room == 101


def test_room_category():
    hotel = hotel_core.Hotel()
    number = hotel.findBestRoom(
        2, "Comfort", "2026-12-10", "2026-12-14"
    )
    room = hotel.findRoom(number)
    assert room.getCategory() == "Comfort"


def test_invalid_guest_count():
    hotel = hotel_core.Hotel()
    with pytest.raises(ValueError):
        hotel.findBestRoom(
            0, "Standard", "2026-12-10", "2026-12-14"
        )


def test_no_suitable_room():
    hotel = hotel_core.Hotel()
    with pytest.raises(RuntimeError):
        hotel.findBestRoom(
            100, "Standard", "2026-12-10", "2026-12-14"
        )


def test_minimum_gap():
    hotel = hotel_core.Hotel()
    guest = hotel.addGuest("Test Guest", "0501234567")

    rooms = [
        room.getNumber()
        for room in hotel.getRooms()
        if room.getCategory() == "Standard"
        and room.getCapacity() >= 2
    ]

    assert len(rooms) >= 2

    hotel.createBooking(
        guest, rooms[0], "2026-12-01", "2026-12-03"
    )

    hotel.createBooking(
        guest, rooms[1], "2026-12-06", "2026-12-10"
    )

    result = hotel.findBestRoom(
        2, "Standard", "2026-12-10", "2026-12-14"
    )

    assert result == rooms[1]
