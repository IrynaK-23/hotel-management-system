import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, timedelta
import hotel_core
from storage import load_data, save_data


class HotelApp:
    def __init__(self, root):
        self.root = root
        self.hotel = hotel_core.Hotel()
        load_data(self.hotel)
        root.title('Hotel Management System')
        root.geometry('1100x720')
        root.minsize(850, 550)
        root.configure(bg='#f0f4f8')
        style = ttk.Style(root)
        style.theme_use('clam')
        style.configure('Treeview', rowheight=30, font=('Arial', 12))
        style.configure('Treeview.Heading', font=('Arial', 12, 'bold'))
        style.configure('TButton', padding=7)
        sidebar = tk.Frame(root, bg='#203449', width=210)
        sidebar.pack(side='left', fill='y')
        sidebar.pack_propagate(False)
        tk.Label(sidebar, text='HOTEL PMS', bg='#203449', fg='white', font=('Arial', 21, 'bold')).pack(pady=25)
        self.content = ttk.Frame(root, padding=20)
        self.content.pack(side='left', fill='both', expand=True)
        for label, action in [('Номери', self.rooms), ('Гості', self.guests), ('Бронювання', self.bookings), ('Доступність', self.availability), ('Вартість проживання', self.pricing), ('Календар', self.calendar), ('Звіт', self.report)]:
            tk.Button(sidebar, text=label, command=action, bg='#304b65', fg='white', highlightbackground='#203449', relief='flat', font=('Arial', 13)).pack(fill='x', padx=12, pady=5, ipady=7)
        self.rooms()

    def page(self, title):
        for widget in self.content.winfo_children():
            widget.destroy()
        ttk.Label(self.content, text=title, font=('Arial', 23, 'bold')).pack(anchor='w', pady=(0, 15))

    def form(self):
        frame = ttk.Frame(self.content)
        frame.pack(fill='x', pady=8)
        return frame

    def field(self, frame, label, default='', choices=None):
        row = ttk.Frame(frame)
        row.pack(fill='x', pady=3)
        ttk.Label(row, text=label, width=26).pack(side='left')
        var = tk.StringVar(value=default)
        if choices is None:
            widget = ttk.Entry(row, textvariable=var, width=30)
        else:
            widget = ttk.Combobox(row, textvariable=var, values=choices, state='readonly', width=28)
        widget.pack(side='left')
        return var

    def button(self, frame, label, action):
        ttk.Button(frame, text=label, command=lambda: self.run(action)).pack(side='left', padx=(0, 8), pady=6)

    def run(self, action):
        try:
            action()
        except (ValueError, RuntimeError, OSError) as error:
            translations = {'Invalid date': 'Некоректна дата', 'Invalid date range': 'Дата виїзду має бути пізнішою', 'Invalid dates': 'Некоректний період', 'Room is already booked': 'Номер зайнятий на ці дати', 'No available rooms': 'Вільних номерів немає', 'Invalid status transition': 'Недопустимий перехід між статусами', 'Guest not found': 'Гостя не знайдено', 'Room not found': 'Номер не знайдено', 'Booking not found': 'Бронювання не знайдено'}
            messagebox.showerror('Помилка', translations.get(str(error), str(error)))

    def table(self, headings, rows):
        frame = ttk.Frame(self.content)
        frame.pack(fill='both', expand=True, pady=8)
        columns = [str(i) for i in range(len(headings))]
        tree = ttk.Treeview(frame, columns=columns, show='headings', height=8)
        for col, heading in zip(columns, headings):
            tree.heading(col, text=heading)
            tree.column(col, width=110, minwidth=55, anchor='center')
        for row in rows:
            tree.insert('', 'end', values=row)
        scroll = ttk.Scrollbar(frame, orient='vertical', command=tree.yview)
        tree.configure(yscrollcommand=scroll.set)
        scroll.pack(side='right', fill='y')
        tree.pack(fill='both', expand=True)
        return tree

    def dates(self, frame):
        start = self.field(frame, 'Початкова дата (YYYY-MM-DD)', date.today().isoformat())
        end = self.field(frame, 'Кінцева дата (YYYY-MM-DD)', (date.today()+timedelta(days=3)).isoformat())
        return start, end

    def period(self, start, end):
        a = date.fromisoformat(start.get().strip())
        b = date.fromisoformat(end.get().strip())
        if b <= a:
            raise ValueError('Кінцева дата має бути пізнішою')
        return a, b

    def room_field(self, frame):
        values = [str(r.getNumber()) for r in self.hotel.getRooms()]
        return self.field(frame, 'Номер кімнати', values[0], values)

    def rooms(self):
        self.page('Номерний фонд')
        self.table(['Номер', 'Категорія', 'Місткість', 'Грн за ніч'], [(r.getNumber(), r.getCategory(), r.getCapacity(), r.getPrice()) for r in self.hotel.getRooms()])

    def guests(self):
        self.page('Гості готелю')
        form = self.form()
        name = self.field(form, 'ПІБ гостя')
        phone = self.field(form, 'Телефон')
        def add():
            n, p = name.get().strip(), phone.get().strip()
            if not any(c.isalpha() for c in n) or any(c.isdigit() for c in n):
                raise ValueError('Некоректне ім’я гостя')
            digits = p.removeprefix('+')
            if not digits.isascii() or not digits.isdigit():
                raise ValueError('Некоректний телефон')
            guest_id = self.hotel.addGuest(n, p)
            save_data(self.hotel)
            messagebox.showinfo('Готово', f'Гостя зареєстровано. ID: {guest_id}')
            self.guests()
        self.button(self.form(), 'Зареєструвати гостя', add)
        self.table(['ID', 'ПІБ', 'Телефон'], [(g.getId(), g.getName(), g.getPhone()) for g in self.hotel.getGuests()])

    def bookings(self):
        self.page('Бронювання')
        form = self.form()
        ids = [str(g.getId()) for g in self.hotel.getGuests()]
        guest = self.field(form, 'ID гостя', ids[0] if ids else '', ids)
        start, end = self.dates(form)
        people = self.field(form, 'Кількість гостей', '2')
        category = self.field(form, 'Категорія', 'Standard', ['Standard', 'Comfort', 'Deluxe'])
        mode = self.field(form, 'Підбір номера', 'Автоматичний', ['Автоматичний', 'Ручний'])
        room = self.room_field(form)
        def create():
            a, b = self.period(start, end)
            count = int(people.get())
            if count <= 0:
                raise ValueError('Некоректна кількість гостей')
            gid = int(guest.get())
            self.hotel.findGuest(gid)
            if mode.get() == 'Автоматичний':
                number = self.hotel.findBestRoom(count, category.get(), a.isoformat(), b.isoformat())
            else:
                number = int(room.get())
                r = self.hotel.findRoom(number)
                if r.getCapacity() < count or r.getCategory() != category.get():
                    raise ValueError('Номер не відповідає вимогам')
            bid = self.hotel.createBooking(gid, number, a.isoformat(), b.isoformat())
            save_data(self.hotel)
            messagebox.showinfo('Готово', f'Бронювання №{bid}, кімната {number}')
            self.bookings()
        self.button(self.form(), 'Створити бронювання', create)
        status = self.field(self.form(), 'Новий статус', 'Confirmed', ['Confirmed', 'CheckedIn', 'CheckedOut', 'NoShow'])
        actions = self.form()
        def selected():
            if not tree.selection():
                raise ValueError('Оберіть бронювання у таблиці')
            return int(tree.item(tree.selection()[0], 'values')[0])
        def change():
            self.hotel.changeBookingStatus(selected(), status.get())
            save_data(self.hotel)
            self.bookings()
        def cancel():
            bid = selected()
            if messagebox.askyesno('Скасування', 'Скасувати обране бронювання?'):
                fee = self.hotel.cancelBooking(bid, date.today().isoformat())
                save_data(self.hotel)
                messagebox.showinfo('Скасовано', f'Штраф: {fee:.2f} грн')
                self.bookings()
        self.button(actions, 'Змінити статус', change)
        self.button(actions, 'Скасувати', cancel)
        tree = self.table(['ID', 'Гість', 'Номер', 'Заїзд', 'Виїзд', 'Статус', 'Штраф'], [(b.getId(), b.getGuestId(), b.getRoomNumber(), b.getCheckInDate(), b.getCheckOutDate(), b.getStatusName(), b.getCancellationFee()) for b in self.hotel.getBookings()])

    def availability(self):
        self.page('Перевірка доступності')
        form = self.form()
        room = self.room_field(form)
        start, end = self.dates(form)
        result = ttk.Label(self.content, text='', font=('Arial', 16))
        def check():
            a, b = self.period(start, end)
            free = self.hotel.isRoomAvailable(int(room.get()), a.isoformat(), b.isoformat())
            result.config(text='Номер вільний' if free else 'Номер зайнятий')
        self.button(self.form(), 'Перевірити', check)
        result.pack(anchor='w', pady=12)

    def pricing(self):
        self.page('Розрахунок вартості')
        form = self.form()
        room = self.room_field(form)
        start, end = self.dates(form)
        extras = []
        for label in ['Сніданок — 300 грн', 'Паркування — 200 грн', 'SPA — 500 грн']:
            var = tk.BooleanVar()
            ttk.Checkbutton(form, text=label, variable=var).pack(anchor='w', pady=3)
            extras.append(var)
        result = ttk.Label(self.content, text='', font=('Arial', 16))
        def calculate():
            a, b = self.period(start, end)
            args = (int(room.get()), a.isoformat(), b.isoformat())
            base = self.hotel.calculatePrice(*args)
            total = self.hotel.calculateTotalPrice(*args, *(v.get() for v in extras))
            result.config(text=f'Проживання: {base:.2f} грн\nРазом: {total:.2f} грн')
        self.button(self.form(), 'Розрахувати', calculate)
        result.pack(anchor='w', pady=12)

    def occupancy(self, report=False):
        self.page('Звіт про завантаженість' if report else 'Календар зайнятості')
        start, end = self.dates(self.form())
        rooms = self.hotel.getRooms()
        headings = ['Показник', 'Значення'] if report else ['Дата'] + [str(r.getNumber()) for r in rooms]
        actions = self.form()
        def calculate():
            a, b = self.period(start, end)
            days = (b-a).days
            if days > 366:
                raise ValueError('Оберіть період до 366 днів')
            rows, categories = [], {}
            occupied = 0
            for i in range(days):
                current = a + timedelta(days=i)
                row = [current.isoformat()]
                for room in rooms:
                    free = self.hotel.isRoomAvailable(room.getNumber(), current.isoformat(), (current+timedelta(days=1)).isoformat())
                    row.append('Вільний' if free else 'Зайнятий')
                    values = categories.setdefault(room.getCategory(), [0, 0])
                    values[0] += 1
                    values[1] += int(not free)
                    occupied += int(not free)
                rows.append(row)
            if report:
                total = days * len(rooms)
                rows = [('Днів', days), ('Номерів', len(rooms)), ('Усього номеро-діб', total), ('Зайнятих', occupied), ('Вільних', total-occupied), ('Завантаженість', f'{occupied/total*100 if total else 0:.2f}%')]
                rows += [(key, f'{v[1]/v[0]*100:.2f}%') for key, v in categories.items()]
            tree.delete(*tree.get_children())
            for row in rows:
                tree.insert('', 'end', values=row)
        self.button(actions, 'Сформувати', calculate)
        tree = self.table(headings, [])

    def calendar(self):
        self.occupancy()

    def report(self):
        self.occupancy(True)


if __name__ == '__main__':
    root = tk.Tk()
    try:
        app = HotelApp(root)
    except Exception as error:
        messagebox.showerror('Помилка запуску', str(error))
        root.destroy()
    else:
        root.mainloop()
