#ifndef ROOM_H
#define ROOM_H

#include <string>

class Room {
private:
    int number;
    int capacity;
    double price;
    std::string category;

public:
    Room(int roomNumber, int roomCapacity,
         double roomPrice, std::string roomCategory = "Standard")
        : number(roomNumber),
          capacity(roomCapacity),
          price(roomPrice),
          category(roomCategory) {}

    int getNumber() const {
        return number;
    }

    int getCapacity() const {
        return capacity;
    }

    double getPrice() const {
        return price;
    }

    std::string getCategory() const {
        return category;
    }
};

#endif
