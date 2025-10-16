import tkinter as tk
import customtkinter as ctk
from datetime import datetime, timedelta
import calendar
from utils.resource_path import resource_path
from authActivity.frontend.main_content.show_to_do_page import ShowToDoPage 



class ShowCalendarPage(ctk.CTkFrame):
    
    def __init__(self, master, backend,show_to_do_page=None, show_notification=None): 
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
        self.show_notification = show_notification  

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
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

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
    def select_date(self, day):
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
            parent,text="Add Task", width=80,
            height=25, fg_color="#5CA3FF",text_color="white", command=lambda: self.add_task(selected_date)
        )
        add_task_btn.place(x=add_task_x, y=y)

        self.active_popup = [add_task_btn]

        # Only show Borrowed Book button if NOT Sunday
        if selected_date.weekday() != 6:
            borrowed_btn = ctk.CTkButton(
                parent,text="Borrowed Book",width=120,
                height=25,fg_color="#007B83",text_color="white",command=lambda: self.borrow_book(selected_date)
            )
            borrowed_btn.place(x=x + 50, y=y)
            self.active_popup.append(borrowed_btn)

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
    def add_task(self, date):
        print("Add Task clicked for", date)
        if self.active_popup:
            for w in self.active_popup:
                w.destroy()
            self.active_popup = None

    def borrow_book(self, borrow_date):
        return_date = borrow_date + timedelta(days=3)
        if return_date.weekday() == 6:
            return_date += timedelta(days=1)

        date_key = return_date.strftime("%Y-%m-%d")

        self.borrowed_books[date_key] = {
            "borrowed_date": borrow_date.strftime("%Y-%m-%d"),
            "returned": False,
        }
        self.backend.borrowed_method("add", title=f"Borrowed on {borrow_date.date()}")
        # show message in bar.py instead of print
        if self.show_notification:
            self.show_notification(f"Borrowed on {borrow_date.date()}, return by {return_date.date()}")

        self.show_calendar()
        if self.active_popup:
            for w in self.active_popup:
                w.destroy()
            self.active_popup = None

    def borrow_book(self, borrow_date):
        return_date = borrow_date + timedelta(days=3)
        if return_date.weekday() == 6:
            return_date += timedelta(days=1)

        date_key = return_date.strftime("%Y-%m-%d")

        self.borrowed_books[date_key] = {
            "borrowed_date": borrow_date.strftime("%Y-%m-%d"),
            "returned": False,
        }

        #
        if self.show_notification:
            self.show_notification(f"Borrowed on {borrow_date.date()}, return by {return_date.date()}")

        self.show_calendar()
        if self.active_popup:
            for w in self.active_popup:
                w.destroy()
        self.active_popup = None


# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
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

            next_month_button = ctk.CTkButton(self.calendar_frame,text=">",
                text_color="white", width=50,command=self.next_month,
                font=("Ubuntu", 40, "bold"), fg_color="#0047A3", hover_color="#5CA3FF",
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
                        self.calendar_frame,text=str(day), width=100,
                        height=80,command=lambda day=day: self.handle_day_click(day),font=("Ubuntu", 20, "bold"), 
                        fg_color=fg_color,text_color=text_color,hover_color="#E6F1FF",)
                    btn.grid(row=week, column=day_col, pady=(0, 30))
                    self.day_buttons[day] = btn
                    day += 1

        self.current_frame = self
        return self

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
    def handle_day_click(self, day):
        date_clicked = datetime(self.current_year, self.current_month, day)
        date_key = date_clicked.strftime("%Y-%m-%d")

        # Destroy old popups
        if self.active_popup:
            for w in self.active_popup:
                w.destroy()
            self.active_popup = None

        btn_widget = self.day_buttons.get(day)
        if not btn_widget:
            return

        x = btn_widget.winfo_x()
        y = btn_widget.winfo_y() - 40
        parent = btn_widget.master
        self.active_popup = []

        #if sunday no borrowed book button
        if date_clicked.weekday() == 6:  # 6 = Sunday
            add_task_btn = ctk.CTkButton(
                parent,text="Add Task",width=80,
                height=25,fg_color="#5CA3FF", text_color="white", command=lambda: self.add_task(date_clicked))
        #center the button
            add_task_btn.place(
                x=x + (btn_widget.winfo_width() // 2) - 50, y=y)
            self.active_popup.append(add_task_btn)
            return

        # task button left side
        add_task_btn = ctk.CTkButton(
            parent, text="Add Task", width=70,
            height=25, fg_color="#5CA3FF", text_color="white", command=lambda: self.add_task(date_clicked),)
        add_task_btn.place(x=x - 40, y=y)
        self.active_popup.append(add_task_btn)

        # --- If borrowed and not returned ---
        if date_key in self.borrowed_books and not self.borrowed_books[date_key]["returned"]:
            book_data = self.borrowed_books[date_key]
            renew_count = book_data.get("renew_count", 0)

    
            return_btn = ctk.CTkButton(
                parent, text="Returned Book", width=100, height=25,
                fg_color="#009688", text_color="white", command=lambda: self.mark_returned(date_clicked),)
            return_btn.place(x=x + 40, y=y)
            self.active_popup.append(return_btn)

            # Renew button max 2 times
            if renew_count < 2:
                renew_btn = ctk.CTkButton(
                    parent, text=f"Renew Book[{renew_count}/2]", width=100,
                    height=25, fg_color="#FF9800", text_color="white", command=lambda: self.renew_book(date_clicked),)
                renew_btn.place(x=x + 150, y=y)
                self.active_popup.append(renew_btn)

        else:
            # Normal day → show Borrow Book button
            borrowed_btn = ctk.CTkButton(
                parent,text="Borrowed Book", width=100, height=25,
                fg_color="#009688", text_color="white",command=lambda: self.borrow_book(date_clicked)
            )
            borrowed_btn.place(x=x + 40, y=y)
            self.active_popup.append(borrowed_btn)

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
    def renew_book(self, current_return_date):
        date_key = current_return_date.strftime("%Y-%m-%d")
        if date_key not in self.borrowed_books:
            if self.show_notification:
                self.show_notification(" No borrowed record found for this date.")
            return

        book_data = self.borrowed_books[date_key]
        renew_count = book_data.get("renew_count", 0)

        if renew_count >= 2:
            if self.show_notification:
                self.show_notification(" Maximum renewals reached (2).")
            return

        new_return_date = current_return_date + timedelta(days=3)
        if new_return_date.weekday() == 6:
            new_return_date += timedelta(days=1)

        new_key = new_return_date.strftime("%Y-%m-%d")
        self.borrowed_books[new_key] = {
            "borrowed_date": book_data["borrowed_date"],
            "returned": False,
            "renew_count": renew_count + 1,
        }
        del self.borrowed_books[date_key]

        # show message in notification bar
        if self.show_notification:
            self.show_notification(f"Book renewed! New return date: {new_return_date.date()} (Renewal #{renew_count + 1})")

        self.show_calendar()
        if self.active_popup:
            for w in self.active_popup:
                w.destroy()
            self.active_popup = None
   
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
  
    def mark_returned(self, date_clicked):
        """Mark book as returned and show notification"""
        date_key = date_clicked.strftime("%Y-%m-%d")

        # Check if that date is a borrowed book
        if date_key not in self.borrowed_books:
            if self.show_notification:
                self.show_notification("No borrowed record found for this date.")
            return

        # Mark as returned
        self.borrowed_books[date_key]["returned"] = True

        # Send notification to bar.py
        if self.show_notification:
            self.show_notification(f"Book returned on {date_clicked.date()} — Very Good!")

        # Refresh UI so teal color disappears
        self.show_calendar()

        # Destroy popup buttons (return / renew)
        if self.active_popup:
            for w in self.active_popup:
                w.destroy()
            self.active_popup = None


# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
    def borrow_book(self, borrow_date):
        """Show popup asking how many books to borrow"""

        # ✅ Remove old popups
        if self.active_popup:
            for w in self.active_popup:
                w.destroy()
            self.active_popup = None

       
        # Place popup beside the month title (row 0, column 2)
        popup_frame = ctk.CTkFrame(self.calendar_frame, fg_color="#E8F6F3", corner_radius=10)
        popup_frame.grid(row=0, column=1, padx=(20, 0), pady=(20, 10), sticky="w")


        # Label
        lbl = ctk.CTkLabel(popup_frame, text="How many books you borrow dawg?", text_color="black")
        lbl.pack(pady=(8, 4), padx=10)

        # Entry field
        count_entry = ctk.CTkEntry(popup_frame, placeholder_text="Enter number", width=120)
        count_entry.pack(pady=4)

        # Confirm button
        confirm_btn = ctk.CTkButton(
            popup_frame,
            text="Confirm",
            fg_color="#354eab",
            text_color="white",
            command=lambda: self.confirm_borrow_book(borrow_date, count_entry.get())
        )
        confirm_btn.pack(pady=(6, 8))

    def confirm_borrow_book(self, borrow_date, count_text):
        """Validate number input then borrow book"""
        try:
            count = int(count_text)
            if count <= 0:
                raise ValueError
        except ValueError:
            if self.show_notification:
                self.show_notification("Please enter a valid number of books.")
            return

        # Check if user still has unreturned books
        for record in self.borrowed_books.values():
            if not record["returned"]:
                if self.show_notification:
                    self.show_notification("You must return your current book before borrowing another.")
                return

        # Compute return date (+3 days, skip Sunday)
        return_date = borrow_date + timedelta(days=3)
        if return_date.weekday() == 6:
            return_date += timedelta(days=1)

        date_key = return_date.strftime("%Y-%m-%d")
        self.borrowed_books[date_key] = {
            "borrowed_date": borrow_date.strftime("%Y-%m-%d"),
            "returned": False,
            "book_count": count,
        }
        # ✅ Add this
        self.backend.borrowed_method("add", title=f"Borrowed on {borrow_date.date()}", count=count)


        if self.show_notification:
            self.show_notification(f"Borrowed {count} book(s) on {borrow_date.date()}, return by {return_date.date()}")

        # Refresh calendar and close popup
        self.show_calendar()
        if self.active_popup:
            for w in self.active_popup:
                w.destroy()
            self.active_popup = None

    # - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
    def sum_all_borrowed_books(self):
        """Return total borrowed and unreturned books count"""
        total_books = sum(
            record.get("book_count", 0) for record in self.borrowed_books.values()
        )
        unreturned_books = sum(
            record.get("book_count", 0)
            for record in self.borrowed_books.values()
            if not record["returned"]
        )
        return total_books, unreturned_books

    def update_borrowed_summary(self):
        """Show borrowed book totals in the UI"""
        total, unreturned = self.sum_all_borrowed_books()
        summary_text = f"Total Borrowed: {total} | Unreturned: {unreturned}"

        # If the label already exists, just update it
        if hasattr(self.master, "show_dashboard"):
            self.master.show_dashboard()
        else:
            self.borrow_summary_label = ctk.CTkLabel(
                self.calendar_frame,
                text=summary_text,
                font=("Ubuntu", 18, "bold"),
                text_color="black",
            )
            # Place at top right corner of the calendar
            self.borrow_summary_label.grid(row=0, column=5, columnspan=2, sticky="e", padx=20, pady=10)
