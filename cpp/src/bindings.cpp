#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include "Room.h"
#include "Guest.h"
#include "Booking.h"
#include "Hotel.h"

namespace py = pybind11;

PYBIND11_MODULE(hotel_core, m) {
    py::class_<Room>(m, "Room")
        .def(py::init<int, int, double, std::string>(),
             py::arg("number"),
             py::arg("capacity"),
             py::arg("price"),
             py::arg("category") = "Standard")
        .def("getNumber", &Room::getNumber)
        .def("getCapacity", &Room::getCapacity)
        .def("getPrice", &Room::getPrice)
        .def("getCategory", &Room::getCategory);

    py::class_<Guest>(m, "Guest")
        .def(py::init<int, std::string, std::string>())
        .def("getId", &Guest::getId)
        .def("getName", &Guest::getName)
        .def("getPhone", &Guest::getPhone);

    py::class_<Booking>(m, "Booking")
        .def("getId", &Booking::getId)
        .def("getGuestId", &Booking::getGuestId)
        .def("getRoomNumber", &Booking::getRoomNumber)
        .def("getCheckInDate", &Booking::getCheckInDate)
        .def("getCheckOutDate", &Booking::getCheckOutDate)
        .def("getStatusName", &Booking::getStatusName)
        .def("getCancellationFee", &Booking::getCancellationFee);

    py::class_<Hotel>(m, "Hotel")
        .def(py::init<>())
        .def("getRooms", &Hotel::getRooms)
        .def("findRoom", &Hotel::findRoom)
        .def("addGuest", &Hotel::addGuest)
        .def("getGuests", &Hotel::getGuests)
        .def("findGuest", &Hotel::findGuest)
        .def("isRoomAvailable", &Hotel::isRoomAvailable)
        .def("findBestRoom", &Hotel::findBestRoom)
        .def("createBooking", &Hotel::createBooking)
        .def("getBookings", &Hotel::getBookings)
        .def("changeBookingStatus", &Hotel::changeBookingStatus)
        .def("cancelBooking", &Hotel::cancelBooking)
        .def("calculatePrice", &Hotel::calculatePrice)
        .def("calculateTotalPrice", &Hotel::calculateTotalPrice)
        .def("restoreGuest", &Hotel::restoreGuest)
        .def("restoreBooking", &Hotel::restoreBooking);
}
