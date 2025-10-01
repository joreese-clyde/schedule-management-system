import tkinter as tk
import customtkinter as ctk
from datetime import datetime
import calendar

class ShowCalendarPage(ctk.CTkFrame):
    def __init__(self, master, backend):
        super().__init__(master, fg_color="#f0f0f0")
        self.current_frame = None
        self.backend = backend
        
         # initialize the current month and year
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
        
        
              
# initializing ↑ ↑ ↑ ↑ ↑  - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
        
    def show_page(self, name):
        if name in "show_calendar":
            self.show_calendar()
      
    def clear_frame(self):

        for widget in self.winfo_children():
            widget.destroy()
        self.current_frame = None
        
    def prev_month(self):
        """
        Navigate to the previous month in the calendar.

        Updates the calendar display to show the previous month's days.
        Adjusts the year if necessary.
        """

        if self.current_month == 1:
            self.current_month = 12
            self.current_year -= 1
        else:
            self.current_month -= 1
        self.show_calendar()

    def next_month(self):
        """
        Navigate to the next month in the calendar.

        Updates the calendar display to show the next month's days.
        Adjusts the year if necessary.
        """

        if self.current_month == 12:
            self.current_month = 1
            self.current_year += 1
        else:
            self.current_month += 1
        self.show_calendar()
              
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
        
    def select_date(self, day):
        # """
        # Select a date from the calendar.

        # Parameters:
        # - day (int): The day of the month selected by the user.
        
        # Sets the selected date in the date entry field and closes the calendar popup.
        # """

        # self.selected_date = datetime(self.current_year, self.current_month, day)
        # # Temporarily enable the entry to set the date
        # self.date_entry.configure(state='normal')
        # self.date_entry.delete(0, tk.END)
        # self.date_entry.insert(0, self.selected_date.strftime(self.date_format))
        # #Restore the disabled state if necessary
        # if not self.allow_manual_input:
        #     self.date_entry.configure(state='disabled')
        # self.popup.destroy()
        # self.popup = None
        print(day, "is selected!")
              
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
  
    def show_calendar(self):
        self.clear_frame()
        color1 = "#ffffff"
   
        mainFrame = ctk.CTkFrame(self, fg_color=color1)
        mainFrame.pack(fill="y", expand=True)
        ctk.CTkLabel(mainFrame, text="4", width=1320, height=1).pack()    #Setting width (DO NOT REMOVE)
        
        if hasattr(self, 'calendar_frame'):
            self.calendar_frame.destroy()

        self.calendar_frame = ctk.CTkFrame(mainFrame, fg_color="#e2e2e2")
        self.calendar_frame.pack()
        
        # Add months
        if self.add_months < 0:
            raise ValueError("add_months cannot be negative")
        for i in range(self.add_months):
            if self.current_month == 12:
                self.current_month = 1
                self.current_year += 1
            else:
                self.current_month += 1

        # Subtract months
        if self.subtract_months < 0:
            raise ValueError("subtract_months cannot be negative")
        for i in range(self.subtract_months):
            if self.current_month == 1:
                self.current_month = 12
                self.current_year -= 1
            else:
                self.current_month -= 1
                
        # Month and Year Selector
        month_label = ctk.CTkLabel(self.calendar_frame, text=f"{calendar.month_name[self.current_month].capitalize()}, {self.current_year}", 
                                   text_color="black", font=("Ubuntu", 30, "bold"))
        month_label.grid(row=0, column=1, columnspan=5, pady=(20, 30))

        if self.allow_change_month:
            prev_month_button = ctk.CTkButton(self.calendar_frame, text="<", text_color="white", width=50, command=self.prev_month,
                                              font=("Ubuntu", 40, "bold"), fg_color="#333333", hover_color="#818181")
            prev_month_button.grid(row=0, column=0)

            next_month_button = ctk.CTkButton(self.calendar_frame, text=">", text_color="white", width=50, command=self.next_month, 
                                              font=("Ubuntu", 40, "bold"), fg_color="#333333", hover_color="#818181")
            next_month_button.grid(row=0, column=6)

        # Days of the week header
        days = [calendar.day_name[i][:3].capitalize() for i in range(7)]
        for i, day in enumerate(days):
            lbl = ctk.CTkLabel(self.calendar_frame, text=day, text_color="black", font=("Ubuntu", 20, "bold"))
            lbl.grid(row=1, column=i, padx=70, pady=30)

        # Days in month
        month_days = calendar.monthrange(self.current_year, self.current_month)[1]
        start_day = calendar.monthrange(self.current_year, self.current_month)[0]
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
                    if ctk.get_appearance_mode() == "Light":
                        btn = ctk.CTkButton(self.calendar_frame, text=str(day), width=100, height=80, command=lambda day=day: self.select_date(day), 
                                            font=("Ubuntu", 20, "bold"), fg_color="transparent", text_color="black", hover_color="#818181")
                    else:
                        btn = ctk.CTkButton(self.calendar_frame, text=str(day), width=100, height=80, command=lambda day=day: self.select_date(day), 
                                            font=("Ubuntu", 20, "bold"), fg_color="transparent", text_color="black", hover_color="#818181")
                    btn.grid(row=week, column=day_col, pady=(0, 30))
                    day += 1
        
        self.current_frame = self
        return self
                 
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
   