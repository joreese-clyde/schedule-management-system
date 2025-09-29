import tkinter as tk
import customtkinter as ctk

from PIL import Image

class ShowSchedulePage(ctk.CTkFrame):
    def __init__(self, master, backend):
        super().__init__(master, fg_color="#f0f0f0")
        self.current_frame = None
        self.backend = backend
        
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
      
    def show_page(self, name):
        if name in "show_schedule":
            self.show_schedule()
      
    def clear_frame(self):

        for widget in self.winfo_children():
            widget.destroy()
        self.current_frame = None
        
    def testing_function(self, name):
        print(name, "button is working!")
              
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
  
    def show_schedule(self):
        self.clear_frame()
        color1 = "#ffffff"
        headerFrame = ctk.CTkFrame(self, fg_color=color1, height=50, corner_radius=0)
        headerFrame.pack(fill="x")
        
        open_clock = Image.open("assets/images/main_contents/schedule_icons/clock.png")
        clock_img = ctk.CTkImage(light_image=open_clock, dark_image=open_clock, size=(30, 30))
        
        
        ctk.CTkButton(headerFrame, image=clock_img,text="Create", text_color="black", fg_color="#f5f5f5",
                          font=("Ubuntu", 15, "bold"), cursor="hand2", compound="right", command= lambda t="Schedule Button": self.testing_function(t),
                        hover_color="#E7E7E7", width=110, height=40,).place(relx=1.0, rely=0.0, anchor="ne", x=-25, y=5)
        
        #underline
        underline = ctk.CTkFrame(self, fg_color="#B6B6B6", height=1, border_width=1)
        underline.pack(fill="x")
        
        
        
        
        
        scrollFrame = ctk.CTkScrollableFrame(self, fg_color=color1, width=1320)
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