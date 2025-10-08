import tkinter as tk
import customtkinter as ctk


from PIL import Image
from utils.resource_path import resource_path

class ShowSchedulePage(ctk.CTkFrame):
    def __init__(self, master, backend):
        super().__init__(master, fg_color="#f0f0f0")
        self.current_frame = None
        self.backend = backend
              
# initializing ↑ ↑ ↑ ↑ ↑  - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
            
    def show_page(self, name):
        if name in "show_schedule":
            self.show_schedule()
      
    def clear_frame(self):

        for widget in self.winfo_children():
            widget.destroy()
        self.current_frame = None
        
    def create_schedule(self):
        color1 = "#ffffff"
        color2 = "#f0f0f0"
        if hasattr(self, "create_schedule_visible") and self.create_schedule_visible:
            # Hide safely if frames exist
            if hasattr(self, "create_sched"):
                self.create_sched.pack_forget()
            if hasattr(self, "overlay"):
                self.overlay.place_forget()
            self.create_schedule_visible = False
            return

        else:
            self.create_schedule_visible = True

            # Overlay background (dark transparent frame)
            self.overlay = ctk.CTkFrame(self, fg_color=("transparent"))
            self.overlay.place(relx=0, rely=0, relwidth=1, relheight=1)
            
            # Popup frame
            self.create_sched = ctk.CTkFrame(self.overlay, fg_color=color1, corner_radius=15)
            self.create_sched.pack(pady=20, fill="y", expand=True)
            
            self.create_sched.rowconfigure(1, weight=1)
            self.create_sched.columnconfigure(0, weight=1)
            
            close = ctk.CTkButton(self.create_sched, text="×", text_color="#8B8989", height=10, width=15, font=("Ubuntu", 20),
                                           fg_color=color1, hover_color="#DADADA", corner_radius=100, anchor="ew",
                                           command=self.create_schedule)
            close.grid(row=0, column=0, sticky="e", padx=10, pady=(10, 0))

            scroll = ctk.CTkScrollableFrame(self.create_sched, fg_color=color1, width=430)
            scroll.grid(row=1, column=0, padx=(0, 10), sticky="ns")
            
            ctk.CTkFrame(self.create_sched, fg_color="#FFFFFF", height=1, border_width=1).grid(row=2, column=0, pady=10) #gap/spacing
            
            
            #Teacher Information
            tea_label = ctk.CTkLabel(scroll, text="Teacher Information", text_color="#606060", font=("Ubuntu", 20, "bold"))
            tea_label.grid(row=1, column=0, sticky="w", padx=20, pady=(0, 5))
            
            tea_label_names = ["Teacher Name", "SMC Gmail", "Teacher ID"]
            rw_a = 2
            for i in range(len(tea_label_names)):
                ctk.CTkLabel(scroll, text=tea_label_names[i], text_color="#606060", font=("Ubuntu", 12)).grid(row=rw_a, column=0, sticky="w", padx=20)
                rw_a += 1
                teacher_name = ctk.CTkEntry(scroll, placeholder_text="Add name", text_color="black", fg_color=color1, border_width=1, 
                                    border_color="#e6e6e6", font=("Arial", 15), width=400, height=45)
                teacher_name.grid(row=rw_a, column=0, padx=20, pady=(0, 10), sticky="w")
                rw_a += 1
            
            
            #line
            ctk.CTkFrame(scroll, fg_color="#BCBCBC", height=1, width=390, border_width=1).grid(row=8, column=0, sticky="s", pady=(20, 30))
            
            
            #Subject Information
            sub_label = ctk.CTkLabel(scroll, text="Subject Information", text_color="#606060", font=("Ubuntu", 20, "bold"))
            sub_label.grid(row=9, column=0, sticky="w", padx=20, pady=(0, 5))
            
            sub_label_names = ["Subject Name", "Subject Code", "Section"]
            rw_b = 10
            for i in range(len(sub_label_names)):
                ctk.CTkLabel(scroll, text=sub_label_names[i], text_color="#606060", font=("Ubuntu", 12)).grid(row=rw_b, column=0, sticky="w", padx=20)
                rw_b += 1
                subject_name = ctk.CTkEntry(scroll, placeholder_text="Add name", text_color="black", fg_color=color1, border_width=1, 
                                    border_color="#e6e6e6", font=("Arial", 15), width=400, height=45)
                subject_name.grid(row=rw_b, column=0, padx=20, pady=(0, 10), sticky="w")
                rw_b += 1
            
            #Time
            ctk.CTkLabel(scroll, text="Time", text_color="#606060", font=("Ubuntu", 12)).grid(row=16, column=0, sticky="w", padx=20)
            ctk.CTkLabel(scroll, text="to", text_color="#606060", font=("Ubuntu", 12)).grid(row=17, column=0, padx=(0, 0), sticky="n")
            time_start = ctk.CTkOptionMenu(scroll, values=None, fg_color="#f1f1f1", text_color="black", font=("Arial", 14),
                                         button_color="#ACACAC", button_hover_color="#DADADA", width=180,
                                         dropdown_fg_color=color1, dropdown_text_color="black")
            time_start.grid(row=17, column=0, padx=20, pady=(0, 10), sticky="w")
            
            time_end = ctk.CTkOptionMenu(scroll, values=None, fg_color="#f1f1f1", text_color="black", font=("Arial", 14),
                                         button_color="#ACACAC", button_hover_color="#DADADA", width=180,
                                         dropdown_fg_color=color1, dropdown_text_color="black")
            time_end.grid(row=17, column=0, padx=20, pady=(0, 10), sticky="e")
            
            #Day
            ctk.CTkLabel(scroll, text="Day", text_color="#606060", font=("Ubuntu", 12)).grid(row=18, column=0, sticky="w", padx=20)
            ctk.CTkLabel(scroll, text="and", text_color="#606060", font=("Ubuntu", 12)).grid(row=19, column=0, padx=(0, 0), sticky="n")
            day1 = ctk.CTkOptionMenu(scroll, values=None, fg_color="#f1f1f1", text_color="black", font=("Arial", 14),
                                         button_color="#ACACAC", button_hover_color="#DADADA", width=180,
                                         dropdown_fg_color=color1, dropdown_text_color="black")
            day1.grid(row=19, column=0, padx=20, pady=(0, 10), sticky="w")
            
            day2 = ctk.CTkOptionMenu(scroll, values=None, fg_color="#f1f1f1", text_color="black", font=("Arial", 14),
                                         button_color="#ACACAC", button_hover_color="#DADADA", width=180,
                                         dropdown_fg_color=color1, dropdown_text_color="black")
            day2.grid(row=19, column=0, padx=20, pady=(0, 10), sticky="e")
            
            #Room
            ctk.CTkLabel(scroll, text="Room", text_color="#606060", font=("Ubuntu", 12)).grid(row=20, column=0, sticky="w", padx=20)  
            room = ctk.CTkEntry(scroll, placeholder_text="Add room", text_color="black", fg_color=color1, border_width=1, 
                                    border_color="#e6e6e6", font=("Arial", 15), width=200, height=45)
            room.grid(row=21, column=0, padx=20, pady=(0, 10), sticky="w")

            #Units
            ctk.CTkLabel(scroll, text="Units", text_color="#606060", font=("Ubuntu", 12)).grid(row=20, column=0, sticky="e", padx=(0, 150))  
            units = ctk.CTkEntry(scroll, placeholder_text="Add units", text_color="black", fg_color=color1, border_width=1, 
                                    border_color="#e6e6e6", font=("Arial", 15), width=160, height=45)
            units.grid(row=21, column=0, padx=20, pady=(0, 10), sticky="e")
            
            #Choose a color
            ctk.CTkLabel(scroll, text="Enter any color for your Schedule", text_color="#606060", font=("Ubuntu", 12)).grid(row=22, column=0, sticky="w", padx=20)  
            units = ctk.CTkEntry(scroll, placeholder_text="ex. blue or #0000FF (hex code)", text_color="black", fg_color=color1, border_width=1, 
                                    border_color="#e6e6e6", font=("Arial", 15), width=220, height=45)
            units.grid(row=23, column=0, padx=20, pady=(0, 10), sticky="w")
            
            save_schedule = ctk.CTkButton(scroll, text="Save", text_color="#ffffff", height=40, width=20, font=("Ubuntu", 15),
                                            fg_color="#2068C6", hover_color="#4C82CA", corner_radius=100, anchor="ew",
                                            command=None)  
            save_schedule.grid(row=24, column=0, padx=20, pady=(20, 15), sticky="e")
            
            
            
            
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
  
    def show_schedule(self):
        self.clear_frame()
        color1 = "#ffffff"

        
        scrollFrame = ctk.CTkScrollableFrame(self, fg_color=color1, width=1300)
        scrollFrame.pack(fill="y", expand=True, pady=(0, 0))
    
        
        widgetFrame = ctk.CTkFrame(scrollFrame, fg_color=color1,)
        widgetFrame.pack()
        top_label = [
            "Time", "Monday" ,"Tuesday" ,"Wednesday" ,"Thursday" ,"Friday" ,"Saturday" ,"Sunday",  
        ]
        time = [
            "7:30 AM - 8:00 AM", "8:00 AM - 8:30 AM", "8:30 AM - 9:00 AM", "9:00 AM - 9:30 AM", " 9:30 AM - 10:00 AM", 
            "10:00 AM - 10:30 AM", "10:30 AM - 11:00 AM", "11:00 AM - 11:30 AM", "11:30 AM - 12:00 PM", "12:00 PM - 12:30 PM", 
            "12:30 PM - 1:00 PM", "1:00 PM - 1:30 PM", "1:30 PM - 2:00 PM", "2:00 PM - 2:30 PM", "2:30 PM - 3:00 PM", 
            "3:00 PM - 3:30 PM", "3:30 PM - 4:00 PM", "4:00 PM - 4:30 PM", "4:30 PM - 5:00 PM", "5:00 PM - 5:30 PM", 
            "5:30 PM - 6:00 PM", "6:00 PM - 6:30 PM", "6:30 PM - 7:00 PM", "7:00 PM - 7:30 PM"
        ]
        
        for i in range(len(top_label)):
            ctk.CTkLabel(widgetFrame, text=top_label[i], font=("Calibri", 15, "bold"), fg_color=color1, text_color="black", 
                         ).grid(row=1, column=i, padx=50, pady=10)
            
            
        for i in range(len(time)):
            ctk.CTkLabel(widgetFrame, text=time[i], font=("Calibri", 15, "bold"), fg_color=color1, text_color="black"
                         ).grid(row=i + 2, column=0, pady=10)
        
        self.current_frame = self