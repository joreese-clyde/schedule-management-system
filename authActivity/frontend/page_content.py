import tkinter as tk
import customtkinter as ctk

from PIL import Image

class PageContent(ctk.CTkFrame):
    def __init__(self, master, backend):
        super().__init__(master, fg_color="#f0f0f0")
        self.current_frame = None
        self.backend = backend
        
        self.pages = {
            "show_dashboard": self.show_dashboard,
            "show_personal_info": self.show_personal_info,
            "show_schedule": self.show_schedule,
            "show_to_do": self.show_to_do,
            "show_calendar": self.show_calendar
        }
              
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
        
    def show_page(self, name):
        if name in self.pages:
            self.current_frame = self.pages[name]()  
            
    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()
        self.current_frame = None
        
    def testing_function(self, name):
        print(name, "is working and is now a clickable label")
        
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
    def show_dashboard(self):
        self.clear_frame()
        color1 = "#ffffff"
        mainFrame = ctk.CTkFrame(self, fg_color=color1)
        mainFrame.pack(fill="y", expand=True, pady=(5, 0))
        ctk.CTkLabel(mainFrame, text="1", width=1320).pack()    #Setting width (DO NOT REMOVE)
        
        
        self.current_frame = mainFrame
        return mainFrame
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 

    def show_personal_info(self):
        self.clear_frame()
        color1 = "#ffffff"
        mainFrame = ctk.CTkFrame(self, fg_color=color1)
        mainFrame.pack(fill="y", expand=True, pady=(5, 0))
        ctk.CTkLabel(mainFrame, text="2", width=1320).pack()    #Setting width (DO NOT REMOVE)
        
        
        self.current_frame = mainFrame
        return mainFrame
        
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 

    # def show_create(self): (is on a separate file)
    
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

    def show_schedule(self):
        self.clear_frame()
        color1 = "#ffffff"
        scrollFrame = ctk.CTkScrollableFrame(self, fg_color=color1, width=1320)
        scrollFrame.pack(fill="y", expand=True, pady=(5, 0))
        
        ctk.CTkLabel(scrollFrame, text="Wala pa nahuman", text_color="black", font=("Calibri", 20, "bold")).pack(pady=10)
        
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
                         ).grid(row=0, column=i, padx=50, pady=10)
            
            
        for i in range(len(time)):
            ctk.CTkLabel(widgetFrame, text=time[i], font=("Calibri", 15, "bold"), fg_color=color1, text_color="black"
                         ).grid(row=i + 1, column=0, pady=10)
        
        self.current_frame = scrollFrame
        return scrollFrame
        
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
    def show_to_do(self):
        self.clear_frame()
        color1 = "#ffffff"
        mainFrame = ctk.CTkFrame(self, fg_color=color1)
        mainFrame.pack(fill="y", expand=True, pady=(5, 0))
        ctk.CTkLabel(mainFrame, text="4", width=1320).pack()    #Setting width (DO NOT REMOVE)
        
        
        btn_frame = ctk.CTkFrame(mainFrame)
        
        
        
        
        
        
        
        self.current_frame = mainFrame
        return mainFrame
        
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

    def show_calendar(self):
        self.clear_frame()
        color1 = "#ffffff"
        mainFrame = ctk.CTkFrame(self, fg_color=color1)
        mainFrame.pack(fill="y", expand=True, pady=(5, 0))
        ctk.CTkLabel(mainFrame, text="5", width=1320).pack()    #Setting width (DO NOT REMOVE)
        
        
        self.current_frame = mainFrame
        return mainFrame
