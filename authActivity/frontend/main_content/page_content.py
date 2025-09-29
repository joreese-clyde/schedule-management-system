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
        print(name, "button is working!")
        
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
    def show_dashboard(self):
        self.clear_frame()
        color1 = "#ffffff"
  
        headerFrame = ctk.CTkFrame(self, fg_color=color1, height=50, corner_radius=0)
        headerFrame.pack(fill="x")
        
        ctk.CTkButton(headerFrame ,text="Dashboard", text_color="black", fg_color="#f5f5f5",
                          font=("Ubuntu", 15, "bold"), cursor="hand2", compound="right", command= lambda t="Dashboard Header": self.testing_function(t),
                        hover_color="#E7E7E7", width=110, height=40,).place(relx=1.0, rely=0.0, anchor="ne", x=-25, y=5)
        #underline
        underline = ctk.CTkFrame(self, fg_color="#B6B6B6", height=1, border_width=1)
        underline.pack(fill="x")
        
        
        
        
        mainFrame = ctk.CTkFrame(self, fg_color=color1)
        mainFrame.pack(fill="y", expand=True)
        ctk.CTkLabel(mainFrame, text="4", width=1320).pack()    #Setting width (DO NOT REMOVE)
        
        
        btn_frame = ctk.CTkFrame(mainFrame)
    
        
        
        self.current_frame = self
        return self
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 

    def show_personal_info(self):
        self.clear_frame()
        color1 = "#ffffff"
  
        headerFrame = ctk.CTkFrame(self, fg_color=color1, height=50, corner_radius=0)
        headerFrame.pack(fill="x")
        
        ctk.CTkButton(headerFrame ,text="Personal Information", text_color="black", fg_color="#f5f5f5",
                          font=("Ubuntu", 15, "bold"), cursor="hand2", compound="right", command= lambda t="Personal Information Header": self.testing_function(t),
                        hover_color="#E7E7E7", width=110, height=40,).place(relx=1.0, rely=0.0, anchor="ne", x=-25, y=5)
        #underline
        underline = ctk.CTkFrame(self, fg_color="#B6B6B6", height=1, border_width=1)
        underline.pack(fill="x")
        
        
        
        
        mainFrame = ctk.CTkFrame(self, fg_color=color1)
        mainFrame.pack(fill="y", expand=True)
        ctk.CTkLabel(mainFrame, text="4", width=1320).pack()    #Setting width (DO NOT REMOVE)
        
        
        btn_frame = ctk.CTkFrame(mainFrame)
    
        
        
        self.current_frame = self
        return self
        
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 

    # def show_schedule(self): (is on a separate file)
    
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
    def show_to_do(self):
        self.clear_frame()
        color1 = "#ffffff"
  
        headerFrame = ctk.CTkFrame(self, fg_color=color1, height=50, corner_radius=0)
        headerFrame.pack(fill="x")
        
        open_clock = Image.open("assets/images/main_contents/schedule_icons/check_list.png")
        clock_img = ctk.CTkImage(light_image=open_clock, dark_image=open_clock, size=(30, 30))
        
        ctk.CTkButton(headerFrame, image=clock_img,text="Create", text_color="black", fg_color="#f5f5f5",
                          font=("Ubuntu", 15, "bold"), cursor="hand2", compound="right", command= lambda t="To Do Button": self.testing_function(t),
                        hover_color="#E7E7E7", width=110, height=40,).place(relx=1.0, rely=0.0, anchor="ne", x=-23, y=5)
        #underline
        underline = ctk.CTkFrame(self, fg_color="#B6B6B6", height=1, border_width=1)
        underline.pack(fill="x")
        
        
        
        
        mainFrame = ctk.CTkFrame(self, fg_color=color1)
        mainFrame.pack(fill="y", expand=True)
        ctk.CTkLabel(mainFrame, text="4", width=1320).pack()    #Setting width (DO NOT REMOVE)
        
        
        btn_frame = ctk.CTkFrame(mainFrame)
    
        
        
        self.current_frame = self
        return self
        
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

    def show_calendar(self):
        self.clear_frame()
        color1 = "#ffffff"
  
        headerFrame = ctk.CTkFrame(self, fg_color=color1, height=50, corner_radius=0)
        headerFrame.pack(fill="x")
        
        open_clock = Image.open("assets/images/main_contents/schedule_icons/planner.png")
        clock_img = ctk.CTkImage(light_image=open_clock, dark_image=open_clock, size=(30, 30))
        
        ctk.CTkButton(headerFrame, image=clock_img,text="Create", text_color="black", fg_color="#f5f5f5",
                          font=("Ubuntu", 15, "bold"), cursor="hand2", compound="right", command= lambda t="Calendar Button": self.testing_function(t),
                        hover_color="#E7E7E7", width=110, height=40,).place(relx=1.0, rely=0.0, anchor="ne", x=-25, y=5)
        #underline
        underline = ctk.CTkFrame(self, fg_color="#B6B6B6", height=1, border_width=1)
        underline.pack(fill="x")
        
        
        
        
        mainFrame = ctk.CTkFrame(self, fg_color=color1)
        mainFrame.pack(fill="y", expand=True)
        ctk.CTkLabel(mainFrame, text="4", width=1320).pack()    #Setting width (DO NOT REMOVE)
        
        
        btn_frame = ctk.CTkFrame(mainFrame)
    
        
        
        self.current_frame = self
        return self
