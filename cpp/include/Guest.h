#ifndef GUEST_H
#define GUEST_H

#include <string>
#include <stdexcept>

class Guest {
private:
    int id;
    std::string name;
    std::string phone;

public:
    Guest(int guestId, std::string guestName,
          std::string guestPhone)
        : id(guestId), name(guestName), phone(guestPhone) {

        if (name.empty() || phone.empty()) {
            throw std::invalid_argument("Invalid guest data");
        }
    }

    int getId() const {
        return id;
    }

    std::string getName() const {
        return name;
    }

    std::string getPhone() const {
        return phone;
    }
};

#endif
