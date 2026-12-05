from storage import save_data, load_data
import hotel_core

hotel = hotel_core.Hotel()


def show_room(room):
    print("Номер:", room.getNumber(),
          "| Категорія:", room.getCategory(),
          "| Місткість:", room.getCapacity(),
          "| Ціна за ніч:", room.getPrice(), "грн")


def check_room():
    try:
        number = int(input("Введіть номер кімнати: "))
        show_room(hotel.findRoom(number))
    except ValueError:
        print("Некоректний номер кімнати")
    except RuntimeError:
        print("Кімнату не знайдено")


def show_rooms():
    print("\nНомерний фонд готелю:")

    for room in hotel.getRooms():
        show_room(room)


def add_guest():
    name = input("Введіть ПІБ гостя: ").strip()
    phone = input("Введіть номер телефону: ").strip()

    if not name or not phone:
        print("Заповніть усі поля")
        return

    if not any(c.isalpha() for c in name) or any(c.isdigit() for c in name):
        print("Некоректне ім'я гостя")
        return

    digits = phone.removeprefix("+")

    if not digits.isascii() or not digits.isdigit():
        print("Некоректний номер телефону")
        return

    try:
        guest_id = hotel.addGuest(name, phone)
        print("Гостя успішно зареєстровано")
        print("ID гостя:", guest_id)
    except ValueError:
        print("Некоректні дані гостя")


def show_guests():
    guests = hotel.getGuests()

    if not guests:
        print("Зареєстрованих гостей немає")
        return

    print("\nСписок гостей:")

    for guest in guests:
        print("ID:", guest.getId(),
              "| ПІБ:", guest.getName(),
              "| Телефон:", guest.getPhone())


def create_booking():
    if not hotel.getGuests():
        print("Спочатку зареєструйте гостя")
        return

    show_guests()

    try:
        guest_id = int(input("Введіть ID гостя: "))
        hotel.findGuest(guest_id)

        check_in = input("Дата заїзду (YYYY-MM-DD): ")
        check_out = input("Дата виїзду (YYYY-MM-DD): ")

        people = int(input("Кількість гостей: "))

        if people <= 0:
            print("Некоректна кількість гостей")
            return

        print("1. Standard")
        print("2. Comfort")
        print("3. Deluxe")

        categories = {
            "1": "Standard",
            "2": "Comfort",
            "3": "Deluxe"
        }

        choice = input("Оберіть категорію: ")

        if choice not in categories:
            print("Некоректна категорія")
            return

        category = categories[choice]

        print("1. Автоматичний підбір номера")
        print("2. Вибрати номер вручну")

        mode = input("Оберіть спосіб: ")

        if mode == "1":
            room_number = hotel.findBestRoom(
                people, category, check_in, check_out
            )

        elif mode == "2":
            room_number = int(input("Введіть номер кімнати: "))
            room = hotel.findRoom(room_number)

            if room.getCapacity() < people:
                print("Недостатня місткість номера")
                return

            if room.getCategory() != category:
                print("Номер не відповідає категорії")
                return

        else:
            print("Некоректна команда")
            return

        booking_id = hotel.createBooking(
            guest_id, room_number, check_in, check_out
        )

        print("Бронювання успішно створено")
        print("ID бронювання:", booking_id)
        print("Номер кімнати:", room_number)

    except ValueError:
        print("Некоректні дані або дати")

    except RuntimeError as error:
        messages = {
            "Guest not found": "Гостя не знайдено",
            "Room not found": "Номер не знайдено",
            "Room is already booked": "Номер зайнятий на ці дати",
            "No available rooms": "Вільних номерів немає"
        }

        print(messages.get(str(error), str(error)))


def show_bookings():
    bookings = hotel.getBookings()

    if not bookings:
        print("Бронювань немає")
        return

    print("\nСписок бронювань:")

    for booking in bookings:
        print("ID:", booking.getId(),
              "| Гість:", booking.getGuestId(),
              "| Номер:", booking.getRoomNumber(),
              "| Заїзд:", booking.getCheckInDate(),
              "| Виїзд:", booking.getCheckOutDate(),
              "| Статус:", booking.getStatusName())


def check_availability():
    try:
        number = int(input("Введіть номер кімнати: "))
        check_in = input("Дата заїзду (YYYY-MM-DD): ")
        check_out = input("Дата виїзду (YYYY-MM-DD): ")

        if hotel.isRoomAvailable(number, check_in, check_out):
            print("Номер вільний на обрані дати")
        else:
            print("Номер зайнятий на обрані дати")

    except ValueError:
        print("Некоректні дані або дати")
    except RuntimeError:
        print("Номер не знайдено")



def change_booking_status():
    show_bookings()

    try:
        booking_id = int(input("Введіть ID бронювання: "))

        print("1. Підтвердити бронювання")
        print("2. Заселити гостя")
        print("3. Виселити гостя")
        print("4. Позначити неявку")

        statuses = {
            "1": "Confirmed",
            "2": "CheckedIn",
            "3": "CheckedOut",
            "4": "NoShow"
        }

        choice = input("Оберіть новий статус: ")

        if choice not in statuses:
            print("Некоректний вибір")
            return

        hotel.changeBookingStatus(
            booking_id, statuses[choice]
        )

        print("Статус успішно змінено")

    except (ValueError, RuntimeError) as error:
        print("Помилка:", error)


def cancel_booking():
    from datetime import date

    show_bookings()

    try:
        booking_id = int(input("Введіть ID бронювання: "))

        fee = hotel.cancelBooking(
            booking_id, date.today().isoformat()
        )

        print("Бронювання скасовано")
        print("Штраф:", fee, "грн")

    except (ValueError, RuntimeError) as error:
        print("Помилка:", error)



def calculate_price():
    try:
        room_number = int(input("Введіть номер кімнати: "))
        check_in = input("Дата заїзду (YYYY-MM-DD): ")
        check_out = input("Дата виїзду (YYYY-MM-DD): ")

        total = hotel.calculatePrice(
            room_number, check_in, check_out
        )

        print("Загальна вартість проживання:",
              round(total, 2), "грн")

    except (ValueError, RuntimeError) as error:
        print("Помилка:", error)



def calculate_total_price():
    try:
        room_number = int(input("Введіть номер кімнати: "))
        check_in = input("Дата заїзду (YYYY-MM-DD): ")
        check_out = input("Дата виїзду (YYYY-MM-DD): ")

        print("Додаткові послуги:")
        print("Сніданок - 300 грн")
        print("Паркування - 200 грн")
        print("SPA - 500 грн")

        breakfast = input("Додати сніданок? (1 - так, 0 - ні): ")
        parking = input("Додати паркування? (1 - так, 0 - ні): ")
        spa = input("Додати SPA? (1 - так, 0 - ні): ")

        if any(value not in ("0", "1") for value in
               (breakfast, parking, spa)):
            print("Некоректний вибір послуги")
            return

        total = hotel.calculateTotalPrice(
            room_number,
            check_in,
            check_out,
            breakfast == "1",
            parking == "1",
            spa == "1"
        )

        print("Загальна вартість з послугами:", total, "грн")

    except (ValueError, RuntimeError) as error:
        print("Помилка:", error)



def show_calendar():
    from datetime import date, timedelta

    try:
        start = date.fromisoformat(
            input("Початкова дата (YYYY-MM-DD): ")
        )
        end = date.fromisoformat(
            input("Кінцева дата (YYYY-MM-DD): ")
        )

        if end <= start:
            print("Некоректний період")
            return

        rooms = hotel.getRooms()

        print("Календар зайнятості")
        print("В - вільний, З - зайнятий")

        print("Дата".ljust(14), end="")

        for room in rooms:
            print(str(room.getNumber()).center(7), end="")

        print()

        current = start

        while current < end:
            next_day = current + timedelta(days=1)

            print(current.isoformat().ljust(14), end="")

            for room in rooms:
                available = hotel.isRoomAvailable(
                    room.getNumber(),
                    current.isoformat(),
                    next_day.isoformat()
                )

                symbol = "В" if available else "З"
                print(symbol.center(7), end="")

            print()
            current = next_day

    except (ValueError, RuntimeError) as error:
        print("Помилка:", error)



def show_occupancy_report():
    from datetime import date, timedelta

    try:
        start = date.fromisoformat(
            input("Початкова дата (YYYY-MM-DD): ")
        )
        end = date.fromisoformat(
            input("Кінцева дата (YYYY-MM-DD): ")
        )

        if end <= start:
            print("Некоректний період")
            return

        rooms = hotel.getRooms()
        days = (end - start).days
        total = len(rooms) * days
        occupied = 0

        categories = {}

        for room in rooms:
            category = room.getCategory()

            if category not in categories:
                categories[category] = [0, 0]

            categories[category][0] += days

            current = start

            while current < end:
                next_day = current + timedelta(days=1)

                if not hotel.isRoomAvailable(
                    room.getNumber(),
                    current.isoformat(),
                    next_day.isoformat()
                ):
                    occupied += 1
                    categories[category][1] += 1

                current = next_day

        percent = occupied / total * 100 if total else 0

        print("Звіт про завантаженість готелю")
        print("Період:", start, "-", end)
        print("Кількість днів:", days)
        print("Кількість номерів:", len(rooms))
        print("Усього номеро-діб:", total)
        print("Зайнятих номеро-діб:", occupied)
        print("Вільних номеро-діб:", total - occupied)
        print(f"Завантаженість готелю: {percent:.2f}%")

        print("Завантаженість за категоріями:")

        for category, values in categories.items():
            rate = values[1] / values[0] * 100
            print(f"{category}: {rate:.2f}%")

    except (ValueError, RuntimeError) as error:
        print("Помилка:", error)


def main():
    try:
        load_data(hotel)
        print("Дані успішно завантажено")
    except Exception as error:
        print("Помилка завантаження даних:", error)
        return

    while True:
        print("\nHotel Management System")
        print("1. Інформація про номер")
        print("2. Створення бронювання")
        print("3. Перегляд бронювань")
        print("4. Перегляд усіх номерів")
        print("5. Реєстрація гостя")
        print("6. Перегляд гостей")
        print("7. Перевірка доступності номера")
        print("8. Зміна статусу бронювання")
        print("9. Скасування бронювання")
        print("10. Розрахунок вартості проживання")
        print("11. Розрахунок вартості з додатковими послугами")
        print("12. Календар зайнятості номерів")
        print("13. Звіт про завантаженість готелю")
        print("0. Вихід")

        choice = input("Оберіть дію: ")

        if choice == "1":
            check_room()
        elif choice == "2":
            create_booking()
            try:
                save_data(hotel)
            except OSError as error:
                print("Помилка збереження:", error)
        elif choice == "3":
            show_bookings()
        elif choice == "4":
            show_rooms()
        elif choice == "5":
            add_guest()
            try:
                save_data(hotel)
            except OSError as error:
                print("Помилка збереження:", error)
        elif choice == "6":
            show_guests()
        elif choice == "7":
            check_availability()
        elif choice == "8":
            change_booking_status()
            try:
                save_data(hotel)
            except OSError as error:
                print("Помилка збереження:", error)
        elif choice == "9":
            cancel_booking()
            try:
                save_data(hotel)
            except OSError as error:
                print("Помилка збереження:", error)
        elif choice == "10":
            calculate_price()
        elif choice == "11":
            calculate_total_price()
        elif choice == "12":
            show_calendar()
        elif choice == "13":
            show_occupancy_report()
        elif choice == "0":
            print("Завершення роботи")
            break
        else:
            print("Невідома команда")


if __name__ == "__main__":
    main()
