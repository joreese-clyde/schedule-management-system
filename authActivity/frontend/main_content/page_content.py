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
        
        mainFrame = ctk.CTkFrame(self, fg_color=color1)
        mainFrame.pack(fill="y", expand=True)
        ctk.CTkLabel(mainFrame, text="4", width=1320).pack() #Setting width (DO NOT REMOVE)
        
        profileFrame = ctk.CTkFrame(mainFrame, fg_color="#DBDBDB")
        profileFrame.pack(fill="x", padx=30)
        
        openf_pfp = Image.open("assets/images/user.png")
        pfp_img = ctk.CTkImage(light_image=openf_pfp, dark_image=openf_pfp, size=(180, 180))
        
        pfp = ctk.CTkLabel(profileFrame, image=pfp_img,text="")
        pfp.grid(row=0, column=0, padx=20, pady=20)
        
        name_display = ctk.CTkLabel(profileFrame, text="User Fullname", text_color="black", font=("Ubuntu", 30, "bold"))
        name_display.grid(row=0, column=1, sticky="s", pady=(0, 70))
        
    
        
        
        self.current_frame = self
        return self
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 

    def show_personal_info(self):
        self.clear_frame()
        color1 = "#ffffff"

        
        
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

          
        
        
        mainFrame = ctk.CTkFrame(self, fg_color=color1)
        mainFrame.pack(fill="y", expand=True)
        ctk.CTkLabel(mainFrame, text="4", width=1320).pack()    #Setting width (DO NOT REMOVE)
        
        
        btn_frame = ctk.CTkFrame(mainFrame)
    
        
        
        self.current_frame = self
        return self
