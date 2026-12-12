# Діаграма класів Hotel Management System

Діаграма відображає основні класи системи управління готелем та реалізовані патерни проєктування State, Strategy і Decorator.

```mermaid
classDiagram
    class Room {
        -int number
        -int capacity
        -double price
        -string category
        +getNumber() int
        +getCapacity() int
        +getPrice() double
        +getCategory() string
    }

    class Guest {
        -int id
        -string name
        -string phone
        +getId() int
        +getName() string
        +getPhone() string
    }

    class Booking {
        -int id
        -int guestId
        -int roomNumber
        -string checkInDate
        -string checkOutDate
        +getId() int
        +getGuestId() int
        +getRoomNumber() int
        +getCheckInDate() string
        +getCheckOutDate() string
        +getStatusName() string
        +getCancellationFee() double
        +changeStatus()
        +cancel()
    }

    class Hotel {
        -rooms
        -guests
        -bookings
        +getRooms()
        +findRoom()
        +addGuest()
        +getGuests()
        +findGuest()
        +isRoomAvailable() bool
        +findBestRoom() int
        +createBooking() int
        +getBookings()
        +changeBookingStatus()
        +cancelBooking() double
        +calculatePrice() double
        +calculateTotalPrice() double
        +restoreGuest()
        +restoreBooking()
    }

    class BookingStatus {
        <<enumeration>>
        Created
        Confirmed
        CheckedIn
        CheckedOut
        Cancelled
        NoShow
    }

    class BookingState {
        <<abstract>>
        +getStatus() BookingStatus
        +canChangeTo(next) bool
    }

    class CreatedState
    class ConfirmedState
    class CheckedInState
    class CheckedOutState
    class CancelledState
    class NoShowState

    class PricingStrategy {
        <<abstract>>
        +calculate(price) double
    }

    class StandardPricing {
        +calculate(price) double
    }

    class WeekendPricing {
        +calculate(price) double
    }

    class SeasonalPricing {
        +calculate(price) double
    }

    class CombinedPricing {
        +calculate(price) double
    }

    class Service {
        <<abstract>>
        +getCost() double
    }

    class BasicStay {
        -double price
        +getCost() double
    }

    class ExtraServiceDecorator {
        <<abstract>>
        #service
    }

    class BreakfastDecorator {
        +getCost() double
    }

    class ParkingDecorator {
        +getCost() double
    }

    class SpaDecorator {
        +getCost() double
    }

    Hotel "1" *-- "*" Room
    Hotel "1" *-- "*" Guest
    Hotel "1" *-- "*" Booking

    Booking ..> Guest : guestId
    Booking ..> Room : roomNumber
    Booking --> BookingState
    BookingState ..> BookingStatus

    BookingState <|-- CreatedState
    BookingState <|-- ConfirmedState
    BookingState <|-- CheckedInState
    BookingState <|-- CheckedOutState
    BookingState <|-- CancelledState
    BookingState <|-- NoShowState

    PricingStrategy <|-- StandardPricing
    PricingStrategy <|-- WeekendPricing
    PricingStrategy <|-- SeasonalPricing
    PricingStrategy <|-- CombinedPricing

    CombinedPricing ..> WeekendPricing
    CombinedPricing ..> SeasonalPricing
    Hotel ..> PricingStrategy

    Service <|-- BasicStay
    Service <|-- ExtraServiceDecorator
    ExtraServiceDecorator --> Service

    ExtraServiceDecorator <|-- BreakfastDecorator
    ExtraServiceDecorator <|-- ParkingDecorator
    ExtraServiceDecorator <|-- SpaDecorator

    Hotel ..> Service
```

## Основні класи

Room зберігає номер кімнати, місткість, базову вартість та категорію.

Guest містить інформацію про гостя готелю.

Booking зберігає інформацію про бронювання, дати проживання, стан та штраф за скасування.

Hotel відповідає за управління номерами, гостями, бронюваннями, пошук доступних номерів та розрахунок вартості.

## Реалізовані патерни проєктування

### State

Поведінковий патерн, який використовується для управління станами бронювання та перевірки допустимих переходів між ними.

### Strategy

Поведінковий патерн, який забезпечує розрахунок вартості за стандартним, вихідним, сезонним та комбінованим тарифами.

### Decorator

Структурний патерн, який дозволяє додавати до вартості проживання додаткові послуги: сніданок, паркування та SPA.

## Взаємодія C++ та Python

Основна бізнес-логіка реалізована мовою C++.

Бібліотека pybind11 забезпечує доступ до класів C++ із Python через модуль hotel_core.

Python відповідає за консольний та графічний інтерфейси, збереження даних у JSON, формування календаря зайнятості та звіту про завантаженість готелю.

## Діаграма патерну State

```mermaid
classDiagram
    class Booking {
        +changeStatus()
        +getStatusName()
    }
    class BookingState {
        <<abstract>>
        +getStatus() BookingStatus
        +canChangeTo(next) bool
    }
    Booking --> BookingState
    BookingState <|-- CreatedState
    BookingState <|-- ConfirmedState
    BookingState <|-- CheckedInState
    BookingState <|-- CheckedOutState
    BookingState <|-- CancelledState
    BookingState <|-- NoShowState
```

Патерн використовується для перевірки допустимих переходів між станами бронювання. Наприклад, не можна завершити проживання гостя, якщо він ще не заселився. Кожен клас стану містить власні правила переходу.

## Діаграма патерну Strategy

```mermaid
classDiagram
    class Hotel {
        +calculatePrice() double
    }
    class PricingStrategy {
        <<abstract>>
        +calculate(price) double
    }
    class StandardPricing {
        +calculate(price) double
    }
    class WeekendPricing {
        +calculate(price) double
    }
    class SeasonalPricing {
        +calculate(price) double
    }
    class CombinedPricing {
        +calculate(price) double
    }
    Hotel ..> PricingStrategy
    PricingStrategy <|-- StandardPricing
    PricingStrategy <|-- WeekendPricing
    PricingStrategy <|-- SeasonalPricing
    PricingStrategy <|-- CombinedPricing
    CombinedPricing ..> WeekendPricing
    CombinedPricing ..> SeasonalPricing
```

Патерн дозволяє використовувати різні алгоритми розрахунку вартості проживання. Стандартний тариф залишає базову ціну без змін, вихідний збільшує її на 20%, сезонний — на 30%, а комбінований послідовно застосовує обидва тарифи.

## Діаграма патерну Decorator

```mermaid
classDiagram
    class Service {
        <<abstract>>
        +getCost() double
    }
    class BasicStay {
        -double price
        +getCost() double
    }
    class ExtraServiceDecorator {
        <<abstract>>
        #service
    }
    class BreakfastDecorator {
        +getCost() double
    }
    class ParkingDecorator {
        +getCost() double
    }
    class SpaDecorator {
        +getCost() double
    }
    Service <|-- BasicStay
    Service <|-- ExtraServiceDecorator
    ExtraServiceDecorator --> Service
    ExtraServiceDecorator <|-- BreakfastDecorator
    ExtraServiceDecorator <|-- ParkingDecorator
    ExtraServiceDecorator <|-- SpaDecorator
```

Патерн дозволяє додавати додаткові послуги до вартості проживання без зміни класу BasicStay. Кожен декоратор отримує попередню вартість через метод getCost() і додає ціну відповідної послуги.

## Взаємодія компонентів програми

```mermaid
flowchart TD
    A[Адміністратор] --> B[gui.py - Tkinter]
    A --> C[main.py - консоль]
    B --> D[hotel_core - pybind11]
    C --> D
    D --> E[Hotel - C++]
    E --> F[Room, Guest, Booking]
    E --> G[State, Strategy, Decorator]
    B --> H[storage.py]
    C --> H
    H --> I[JSON]
```

Графічний та консольний інтерфейси використовують спільну логіку C++. Збереження та відновлення даних здійснюється за допомогою Python.

