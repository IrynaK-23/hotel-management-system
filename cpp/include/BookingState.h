#ifndef BOOKING_STATE_H
#define BOOKING_STATE_H

#include <memory>
#include <stdexcept>

enum class BookingStatus {
    Created,
    Confirmed,
    CheckedIn,
    CheckedOut,
    Cancelled,
    NoShow
};

class BookingState {
public:
    virtual ~BookingState() = default;

    virtual BookingStatus getStatus() const = 0;

    virtual bool canChangeTo(BookingStatus next) const = 0;
};

class CreatedState : public BookingState {
public:
    BookingStatus getStatus() const override {
        return BookingStatus::Created;
    }

    bool canChangeTo(BookingStatus next) const override {
        return next == BookingStatus::Confirmed ||
               next == BookingStatus::Cancelled;
    }
};

class ConfirmedState : public BookingState {
public:
    BookingStatus getStatus() const override {
        return BookingStatus::Confirmed;
    }

    bool canChangeTo(BookingStatus next) const override {
        return next == BookingStatus::CheckedIn ||
               next == BookingStatus::Cancelled ||
               next == BookingStatus::NoShow;
    }
};

class CheckedInState : public BookingState {
public:
    BookingStatus getStatus() const override {
        return BookingStatus::CheckedIn;
    }

    bool canChangeTo(BookingStatus next) const override {
        return next == BookingStatus::CheckedOut;
    }
};

class CheckedOutState : public BookingState {
public:
    BookingStatus getStatus() const override {
        return BookingStatus::CheckedOut;
    }

    bool canChangeTo(BookingStatus next) const override {
        return false;
    }
};

class CancelledState : public BookingState {
public:
    BookingStatus getStatus() const override {
        return BookingStatus::Cancelled;
    }

    bool canChangeTo(BookingStatus next) const override {
        return false;
    }
};

class NoShowState : public BookingState {
public:
    BookingStatus getStatus() const override {
        return BookingStatus::NoShow;
    }

    bool canChangeTo(BookingStatus next) const override {
        return false;
    }
};

inline std::shared_ptr<BookingState> createState(
    BookingStatus status) {

    switch (status) {
        case BookingStatus::Created:
            return std::make_shared<CreatedState>();

        case BookingStatus::Confirmed:
            return std::make_shared<ConfirmedState>();

        case BookingStatus::CheckedIn:
            return std::make_shared<CheckedInState>();

        case BookingStatus::CheckedOut:
            return std::make_shared<CheckedOutState>();

        case BookingStatus::Cancelled:
            return std::make_shared<CancelledState>();

        case BookingStatus::NoShow:
            return std::make_shared<NoShowState>();
    }

    throw std::invalid_argument("Invalid status");
}

#endif
