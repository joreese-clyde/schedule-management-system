import tkinter as tk
import customtkinter as ctk
from datetime import datetime, timedelta
import calendar
from utils.resource_path import resource_path
from authActivity.frontend.main_content.show_to_do_page import ShowToDoPage 

class ShowCalendarPage(ctk.CTkFrame):
    def __init__(self, master, backend,show_to_do_page=None): 
        super().__init__(master, fg_color="#f0f0f0")
        self.current_frame = None
        self.backend = backend
        self.show_to_do_page = show_to_do_page


        now = datetime.now()
        self.current_year = now.year
        self.current_month = now.month

        self.date_entry = ctk.CTkEntry(self)
        self.date_entry.grid(row=0, column=0, sticky="ew", padx=5, pady=5)

        self.popup = None
        self.selected_date = None
        self.date_format = "%m/%d/%Y"
        self.allow_manual_input = True
        self.allow_change_month = True
        self.add_months = 0
        self.subtract_months = 0

        
        self.borrowed_books = {}

        self.active_popup = None

    # ------------------------------
    def show_page(self, name):
        if name in "show_calendar":
            self.show_calendar()

    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()
        self.current_frame = None

    def prev_month(self):
        if self.current_month == 1:
            self.current_month = 12
            self.current_year -= 1
        else:
            self.current_month -= 1
        self.show_calendar()

    def next_month(self):
        if self.current_month == 12:
            self.current_month = 1
            self.current_year += 1
        else:
            self.current_month += 1
        self.show_calendar()

    # ------------------------------

    def select_date(self, day):
        """Triggered when user clicks a date"""
        # remove existing popup
        if self.active_popup:
            for w in self.active_popup:
                w.destroy()
            self.active_popup = None

        selected_date = datetime(self.current_year, self.current_month, day)
        self.selected_date = selected_date
        print(day, "is selected!")

        # Find button widget coordinates
        btn_widget = self.day_buttons.get(day)
        if not btn_widget:
            return

        # create frame above button
        x = btn_widget.winfo_x()
        y = btn_widget.winfo_y() - 40  # place above the day
        parent = btn_widget.master

        # Center Add Task button if Sunday
        if selected_date.weekday() == 6:  # Sunday
            add_task_x = x + btn_widget.winfo_width() // 2 - 40  # button width = 80
        else:
            add_task_x = x - 40  # default left offset

        add_task_btn = ctk.CTkButton(
            parent,
            text="Add Task",
            width=80,
            height=25,
            fg_color="#5CA3FF",
            text_color="white",
            command=lambda: self.add_task(selected_date)
        )
        add_task_btn.place(x=add_task_x, y=y)

        self.active_popup = [add_task_btn]

        # Only show Borrowed Book button if NOT Sunday
        if selected_date.weekday() != 6:
            borrowed_btn = ctk.CTkButton(
                parent,
                text="Borrowed Book",
                width=120,
                height=25,
                fg_color="#007B83",
                text_color="white",
                command=lambda: self.borrow_book(selected_date)
            )
            borrowed_btn.place(x=x + 50, y=y)
            self.active_popup.append(borrowed_btn)



    # ------------------------------
    def add_task(self, date):
        print("Add Task clicked for", date)
        if self.active_popup:
            for w in self.active_popup:
                w.destroy()
            self.active_popup = None


        if self.show_to_do_page:
            self.show_to_do_page.create_task(mode="create", date=date)
        else:
            print("show_to_do_page is not connected.")


    def borrow_book(self, borrow_date):
        """Mark date as borrowed and color return date teal"""
        return_date = borrow_date + timedelta(days=3)


        if return_date.weekday() == 6:
            return_date += timedelta(days=1)

        date_key = return_date.strftime("%Y-%m-%d")

        self.borrowed_books[date_key] = {
            "borrowed_date": borrow_date.strftime("%Y-%m-%d"),
            "returned": False,
        }

        print(f"Borrowed on {borrow_date.date()}, return by {return_date.date()}")

        # refresh calendar to color teal
        self.show_calendar()

        # close popup buttons
        if self.active_popup:
            for w in self.active_popup:
                w.destroy()
            self.active_popup = None

    def mark_returned(self, date):
        """Mark teal date as returned"""
        date_key = date.strftime("%Y-%m-%d")
        if date_key in self.borrowed_books:
            self.borrowed_books[date_key]["returned"] = True
            print(f"Book returned on {date.date()}")
        self.show_calendar()

    # ------------------------------
    def show_calendar(self):
        self.clear_frame()
        color1 = "#ffffff"
        mainFrame = ctk.CTkFrame(self, fg_color="#f0f0f0")
        mainFrame.pack(fill="y", expand=True)

        if hasattr(self, "calendar_frame"):
            self.calendar_frame.destroy()

        self.calendar_frame = ctk.CTkFrame(mainFrame, fg_color=color1)
        self.calendar_frame.pack(pady=20)

        if self.add_months < 0:
            raise ValueError("add_months cannot be negative")
        for i in range(self.add_months):
            if self.current_month == 12:
                self.current_month = 1
                self.current_year += 1
            else:
                self.current_month += 1

        if self.subtract_months < 0:
            raise ValueError("subtract_months cannot be negative")
        for i in range(self.subtract_months):
            if self.current_month == 1:
                self.current_month = 12
                self.current_year -= 1
            else:
                self.current_month -= 1

        month_label = ctk.CTkLabel(
            self.calendar_frame,
            text=f"{calendar.month_name[self.current_month].capitalize()} {self.current_year}",
            text_color="black",
            font=("Ubuntu", 30, "bold"),
        )
        month_label.grid(row=0, column=1, columnspan=5, pady=(20, 30))

        if self.allow_change_month:
            prev_month_button = ctk.CTkButton(
                self.calendar_frame,
                text="<",
                text_color="white",
                width=50,
                command=self.prev_month,
                font=("Ubuntu", 40, "bold"),
                fg_color="#0047A3",
                hover_color="#5CA3FF",
            )
            prev_month_button.grid(row=0, column=0)

            next_month_button = ctk.CTkButton(
                self.calendar_frame,
                text=">",
                text_color="white",
                width=50,
                command=self.next_month,
                font=("Ubuntu", 40, "bold"),
                fg_color="#0047A3",
                hover_color="#5CA3FF",
            )
            next_month_button.grid(row=0, column=6)

            days = [calendar.day_name[i][:3].capitalize() for i in range(7)]
            for i, day in enumerate(days):
                text_color = "#950F23" if i == 6 else "black"
                lbl = ctk.CTkLabel(
                    self.calendar_frame,
                    text=day,
                    text_color=text_color,
                    font=("Ubuntu", 20, "bold"),
                )
                lbl.grid(row=1, column=i, padx=70, pady=30)

        # ------------------------------
        month_days = calendar.monthrange(self.current_year, self.current_month)[1]
        start_day = calendar.monthrange(self.current_year, self.current_month)[0]

        self.day_buttons = {}
        day = 1
        for week in range(2, 8):
            for day_col in range(7):
                if week == 2 and day_col < start_day:
                    lbl = ctk.CTkLabel(self.calendar_frame, text="")
                    lbl.grid(row=week, column=day_col)
                elif day > month_days:
                    lbl = ctk.CTkLabel(self.calendar_frame, text="")
                    lbl.grid(row=week, column=day_col)
                else:
                    text_color = "#950F23" if day_col == 6 else "black"
                    fg_color = "transparent"

                    # determine if this date is teal (return date)
                    date_key = datetime(self.current_year, self.current_month, day).strftime("%Y-%m-%d")
                    if date_key in self.borrowed_books:
                        if not self.borrowed_books[date_key]["returned"]:
                            fg_color = "#00B5AD"  # teal
                        else:
                            fg_color = "transparent"

                    btn = ctk.CTkButton(
                        self.calendar_frame,
                        text=str(day),
                        width=100,
                        height=80,
                        command=lambda day=day: self.handle_day_click(day),
                        font=("Ubuntu", 20, "bold"),
                        fg_color=fg_color,
                        text_color=text_color,
                        hover_color="#E6F1FF",
                    )
                    btn.grid(row=week, column=day_col, pady=(0, 30))
                    self.day_buttons[day] = btn
                    day += 1

        self.current_frame = self
        return self

    # ------------------------------
    def handle_day_click(self, day):
        """Handle logic depending on whether it's a teal return date or normal day"""
        date_clicked = datetime(self.current_year, self.current_month, day)
        date_key = date_clicked.strftime("%Y-%m-%d")

        if date_key in self.borrowed_books and not self.borrowed_books[date_key]["returned"]:
            # It's a teal return day → show small return button
            btn_widget = self.day_buttons.get(day)
            if not btn_widget:
                return

            if self.active_popup:
                for w in self.active_popup:
                    w.destroy()
                self.active_popup = None

            x = btn_widget.winfo_x()
            y = btn_widget.winfo_y() - 40
            parent = btn_widget.master

            return_btn = ctk.CTkButton(
                parent,
                text="Returned Book",
                width=120,
                height=25,
                fg_color="#009688",
                text_color="white",
                command=lambda: self.mark_returned(date_clicked),
            )
            return_btn.place(x=x, y=y)
            self.active_popup = [return_btn]
        else:
            # Normal day → show Add Task / Borrow Book options
            self.select_date(day)
