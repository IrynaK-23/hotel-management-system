#ifndef HOTEL_H
#define HOTEL_H

#include <vector>
#include <stdexcept>
#include <ctime>
#include <limits>
#include "Room.h"
#include "Guest.h"
#include "Booking.h"
#include "PricingStrategy.h"
#include "ServiceDecorator.h"

class Hotel {
private:
    std::vector<Room> rooms;
    std::vector<Guest> guests;
    std::vector<Booking> bookings;

    int nextGuestId = 1;
    int nextBookingId = 1;

    static long dateToDays(const std::string& date) {
        if (date.size() != 10 ||
            date[4] != '-' || date[7] != '-') {
            throw std::invalid_argument("Invalid date");
        }

        for (int i = 0; i < 10; i++) {
            if (i != 4 && i != 7 &&
                (date[i] < '0' || date[i] > '9')) {
                throw std::invalid_argument("Invalid date");
            }
        }

        int year = std::stoi(date.substr(0, 4));
        int month = std::stoi(date.substr(5, 2));
        int day = std::stoi(date.substr(8, 2));

        if (year < 1900 || month < 1 || month > 12 ||
            day < 1 || day > 31) {
            throw std::invalid_argument("Invalid date");
        }

        std::tm value{};
        value.tm_year = year - 1900;
        value.tm_mon = month - 1;
        value.tm_mday = day;

        std::time_t result = timegm(&value);

        if (value.tm_year != year - 1900 ||
            value.tm_mon != month - 1 ||
            value.tm_mday != day) {
            throw std::invalid_argument("Invalid date");
        }

        return result / 86400;
    }

    void validateDates(const std::string& checkIn,
                       const std::string& checkOut) const {
        if (dateToDays(checkIn) >= dateToDays(checkOut)) {
            throw std::invalid_argument("Invalid date range");
        }
    }

    bool isActive(const Booking& booking) const {
        return booking.getStatus() != BookingStatus::Cancelled &&
               booking.getStatus() != BookingStatus::NoShow &&
               booking.getStatus() != BookingStatus::CheckedOut;
    }

public:
    Hotel() {
        rooms.emplace_back(101, 2, 1200, "Standard");
        rooms.emplace_back(102, 2, 1200, "Standard");
        rooms.emplace_back(201, 3, 1800, "Comfort");
        rooms.emplace_back(202, 3, 1800, "Comfort");
        rooms.emplace_back(301, 4, 2500, "Deluxe");
        rooms.emplace_back(302, 4, 2500, "Deluxe");
    }

    std::vector<Room> getRooms() const {
        return rooms;
    }

    Room findRoom(int number) const {
        for (const Room& room : rooms) {
            if (room.getNumber() == number) {
                return room;
            }
        }

        throw std::runtime_error("Room not found");
    }

    int addGuest(std::string name, std::string phone) {
        guests.emplace_back(nextGuestId, name, phone);
        return nextGuestId++;
    }

    std::vector<Guest> getGuests() const {
        return guests;
    }

    Guest findGuest(int id) const {
        for (const Guest& guest : guests) {
            if (guest.getId() == id) {
                return guest;
            }
        }

        throw std::runtime_error("Guest not found");
    }

    bool isRoomAvailable(int roomNumber,
                         std::string checkIn,
                         std::string checkOut) const {
        findRoom(roomNumber);
        validateDates(checkIn, checkOut);

        for (const Booking& booking : bookings) {
            if (booking.getRoomNumber() != roomNumber ||
                !isActive(booking)) {
                continue;
            }

            if (checkIn < booking.getCheckOutDate() &&
                checkOut > booking.getCheckInDate()) {
                return false;
            }
        }

        return true;
    }

    int findBestRoom(int people, std::string category,
                     std::string checkIn,
                     std::string checkOut) const {
        validateDates(checkIn, checkOut);

        if (people <= 0) {
            throw std::invalid_argument("Invalid guest count");
        }

        int bestRoom = -1;
        long bestGap = std::numeric_limits<long>::max();

        for (const Room& room : rooms) {
            if (room.getCapacity() < people ||
                room.getCategory() != category) {
                continue;
            }

            if (!isRoomAvailable(room.getNumber(),
                                 checkIn, checkOut)) {
                continue;
            }

            long gap = std::numeric_limits<long>::max();

            for (const Booking& booking : bookings) {
                if (booking.getRoomNumber() != room.getNumber() ||
                    !isActive(booking)) {
                    continue;
                }

                long distance;

                if (booking.getCheckOutDate() <= checkIn) {
                    distance = dateToDays(checkIn) -
                               dateToDays(booking.getCheckOutDate());
                } else {
                    distance = dateToDays(booking.getCheckInDate()) -
                               dateToDays(checkOut);
                }

                if (distance < gap) {
                    gap = distance;
                }
            }

            if (bestRoom == -1 || gap < bestGap) {
                bestRoom = room.getNumber();
                bestGap = gap;
            }
        }

        if (bestRoom == -1) {
            throw std::runtime_error("No available rooms");
        }

        return bestRoom;
    }

    int createBooking(int guestId, int roomNumber,
                      std::string checkIn,
                      std::string checkOut) {
        findGuest(guestId);
        findRoom(roomNumber);

        if (!isRoomAvailable(roomNumber, checkIn, checkOut)) {
            throw std::runtime_error("Room is already booked");
        }

        bookings.emplace_back(nextBookingId, guestId,
                              roomNumber, checkIn, checkOut);

        return nextBookingId++;
    }

    std::vector<Booking> getBookings() const {
        return bookings;
    }

    void changeBookingStatus(int id, std::string status) {
        for (Booking& booking : bookings) {
            if (booking.getId() == id) {
                if (status == "Confirmed") {
                    booking.changeStatus(BookingStatus::Confirmed);
                } else if (status == "CheckedIn") {
                    booking.changeStatus(BookingStatus::CheckedIn);
                } else if (status == "CheckedOut") {
                    booking.changeStatus(BookingStatus::CheckedOut);
                } else if (status == "NoShow") {
                    booking.changeStatus(BookingStatus::NoShow);
                } else {
                    throw std::runtime_error("Invalid status");
                }
                return;
            }
        }

        throw std::runtime_error("Booking not found");
    }

    double cancelBooking(int id, std::string cancellationDate) {
        for (Booking& booking : bookings) {
            if (booking.getId() == id) {
                long days = dateToDays(booking.getCheckInDate()) -
                            dateToDays(cancellationDate);

                double fee = 0;

                if (days <= 1) {
                    fee = findRoom(booking.getRoomNumber()).getPrice();
                }

                booking.cancel(fee);
                return fee;
            }
        }

        throw std::runtime_error("Booking not found");
    }


    double calculatePrice(int roomNumber,
                          std::string checkIn,
                          std::string checkOut) const {
        Room room = findRoom(roomNumber);

        long start = dateToDays(checkIn);
        long end = dateToDays(checkOut);

        if (end <= start) {
            throw std::invalid_argument("Invalid dates");
        }

        double total = 0;

        StandardPricing standard;
        WeekendPricing weekend;
        SeasonalPricing seasonal;
        CombinedPricing combined;

        for (long day = start; day < end; day++) {
            std::time_t seconds = day * 86400;
            std::tm* value = std::gmtime(&seconds);

            int month = value->tm_mon + 1;

            bool isWeekend = value->tm_wday == 0 ||
                             value->tm_wday == 6;

            bool isSeason = month == 6 ||
                            month == 7 ||
                            month == 8 ||
                            month == 12;

            const PricingStrategy* strategy = &standard;

            if (isWeekend && isSeason) {
                strategy = &combined;
            } else if (isWeekend) {
                strategy = &weekend;
            } else if (isSeason) {
                strategy = &seasonal;
            }

            total += strategy->calculate(room.getPrice());
        }

        return total;
    }


    double calculateTotalPrice(
        int roomNumber,
        std::string checkIn,
        std::string checkOut,
        bool breakfast,
        bool parking,
        bool spa) const {

        double price = calculatePrice(
            roomNumber, checkIn, checkOut
        );

        std::shared_ptr<Service> service =
            std::make_shared<BasicStay>(price);

        if (breakfast) {
            service = std::make_shared<BreakfastDecorator>(service);
        }

        if (parking) {
            service = std::make_shared<ParkingDecorator>(service);
        }

        if (spa) {
            service = std::make_shared<SpaDecorator>(service);
        }

        return service->getCost();
    }


    void restoreGuest(int id, std::string name,
                      std::string phone) {
        guests.emplace_back(id, name, phone);

        if (id >= nextGuestId) {
            nextGuestId = id + 1;
        }
    }

    void restoreBooking(int id, int guestId,
                        int roomNumber,
                        std::string checkIn,
                        std::string checkOut,
                        std::string status,
                        double fee) {
        findGuest(guestId);
        findRoom(roomNumber);
        validateDates(checkIn, checkOut);

        BookingStatus savedStatus;

        if (status == "Created") {
            savedStatus = BookingStatus::Created;
        } else if (status == "Confirmed") {
            savedStatus = BookingStatus::Confirmed;
        } else if (status == "CheckedIn") {
            savedStatus = BookingStatus::CheckedIn;
        } else if (status == "CheckedOut") {
            savedStatus = BookingStatus::CheckedOut;
        } else if (status == "Cancelled") {
            savedStatus = BookingStatus::Cancelled;
        } else if (status == "NoShow") {
            savedStatus = BookingStatus::NoShow;
        } else {
            throw std::invalid_argument("Invalid status");
        }

        Booking booking(id, guestId, roomNumber,
                        checkIn, checkOut);

        booking.restoreState(savedStatus, fee);
        bookings.push_back(booking);

        if (id >= nextBookingId) {
            nextBookingId = id + 1;
        }
    }

};

#endif
