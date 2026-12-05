import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "hotel_data.json"


def save_data(hotel):
    data = {
        "guests": [
            {
                "id": guest.getId(),
                "name": guest.getName(),
                "phone": guest.getPhone()
            }
            for guest in hotel.getGuests()
        ],
        "bookings": [
            {
                "id": booking.getId(),
                "guest_id": booking.getGuestId(),
                "room_number": booking.getRoomNumber(),
                "check_in": booking.getCheckInDate(),
                "check_out": booking.getCheckOutDate(),
                "status": booking.getStatusName(),
                "fee": booking.getCancellationFee()
            }
            for booking in hotel.getBookings()
        ]
    }

    temporary_file = DATA_FILE.with_suffix(".tmp")

    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

    temporary_file.replace(DATA_FILE)


def load_data(hotel):
    if not DATA_FILE.exists():
        return

    with DATA_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    for guest in data["guests"]:
        hotel.restoreGuest(
            guest["id"],
            guest["name"],
            guest["phone"]
        )

    for booking in data["bookings"]:
        hotel.restoreBooking(
            booking["id"],
            booking["guest_id"],
            booking["room_number"],
            booking["check_in"],
            booking["check_out"],
            booking["status"],
            booking["fee"]
        )
