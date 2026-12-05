#ifndef BOOKING_H
#define BOOKING_H

#include <string>
#include "BookingState.h"

class Booking {
private:
    int id;
    int guestId;
    int roomNumber;
    std::string checkInDate;
    std::string checkOutDate;
    std::shared_ptr<BookingState> state;
    double cancellationFee = 0;

public:
    Booking(int bookingId, int guest, int room,
            std::string checkIn, std::string checkOut)
        : id(bookingId),
          guestId(guest),
          roomNumber(room),
          checkInDate(checkIn),
          checkOutDate(checkOut),
          state(createState(BookingStatus::Created)) {}

    int getId() const {
        return id;
    }

    int getGuestId() const {
        return guestId;
    }

    int getRoomNumber() const {
        return roomNumber;
    }

    std::string getCheckInDate() const {
        return checkInDate;
    }

    std::string getCheckOutDate() const {
        return checkOutDate;
    }

    BookingStatus getStatus() const {
        return state->getStatus();
    }

    double getCancellationFee() const {
        return cancellationFee;
    }

    void changeStatus(BookingStatus next) {
        if (!state->canChangeTo(next)) {
            throw std::runtime_error(
                "Invalid status transition");
        }

        state = createState(next);
    }

    void cancel(double fee) {
        changeStatus(BookingStatus::Cancelled);
        cancellationFee = fee;
    }

    void restoreState(BookingStatus status, double fee) {
        state = createState(status);
        cancellationFee = fee;
    }

    std::string getStatusName() const {
        switch (getStatus()) {
            case BookingStatus::Created:
                return "Created";
            case BookingStatus::Confirmed:
                return "Confirmed";
            case BookingStatus::CheckedIn:
                return "CheckedIn";
            case BookingStatus::CheckedOut:
                return "CheckedOut";
            case BookingStatus::Cancelled:
                return "Cancelled";
            case BookingStatus::NoShow:
                return "NoShow";
        }

        return "Unknown";
    }
};

#endif
