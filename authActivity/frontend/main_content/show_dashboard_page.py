import tkinter as tk
import customtkinter as ctk
from PIL import Image
from utils.resource_path import resource_path  # Make sure this exists in your project


class ShowDashboardPage(ctk.CTkFrame):
    def __init__(self, master, backend):
        super().__init__(master, fg_color="#ECF4FF")
        self.current_frame = None
        self.backend = backend
        self.user = self.backend.current_user

    def show_page(self, name):
        if name == "show_dashboard":
            self.show_dashboard()

    def clear_frame(self):
        for widget in self.winfo_children():
            if widget.winfo_exists():
                widget.destroy()
        self.current_frame = None

    def testing_function(self, name):
        print(name, "button is working!")


    def show_dashboard(self):
        
    # - - - - - - - - - - - - - - - 
        #user Profile   | ROW 0
    # - - - - - - - - - - - - - - - 
        
        # Clear any previous frames
        self.clear_frame()
        # Colors
        profile_color = "#DBDBDB"
        bg = "#ffffff"
        fg = "#ffffff"
        FGpastel_blue = "#ECF4FF"
        BGpastel_blue = "#ECF4FF"
        
        
        # Main frame
        mainFrame = ctk.CTkFrame(self, fg_color=FGpastel_blue, height=400)
        mainFrame.pack(fill="y", expand=True)

        # width settings (DO NOT REMOVE)
        ctk.CTkFrame(mainFrame, fg_color=FGpastel_blue, height=1, width=1300, border_width=1).grid(row=0, column=0, sticky="n")

        # Profile frame
        profileFrame = ctk.CTkFrame(mainFrame, fg_color=FGpastel_blue)
        profileFrame.grid(row=0, column=0, padx=70, pady=30, sticky="ew")

        # Profile picture
        openf_pfp = Image.open(resource_path("assets/images/user.png"))
        pfp_img = ctk.CTkImage(light_image=openf_pfp, dark_image=openf_pfp, size=(180, 180))
        pfp_label = ctk.CTkLabel(profileFrame, image=pfp_img, text="")
        pfp_label.grid(row=0, column=0, padx=20, pady=20)

        # self.firstname = self.backend.firstname
        firstname = self.backend.accounts[self.user]['personal_info']['firstname']
        print(self.user)
        name_label = ctk.CTkLabel(profileFrame, text=f"Mabuhay! {firstname}", text_color="black", font=("Ubuntu", 45), anchor="w")
        name_label.grid(row=0, column=1, sticky="s", pady=(20, 70), padx=10)
        
        
        
        box_border_color = "#CFCFCF"
        
        

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
    # - - - - - - - - - - - - - 
        #Pending   | ROW 1
    # - - - - - - - - - - - - -
   
        display4 = ctk.CTkFrame(mainFrame, fg_color="#ffffff", bg_color=BGpastel_blue, border_color=box_border_color, border_width=1, corner_radius=15)
        display4.grid(row=1, column=0, sticky="ns", padx=(0, 600), pady=(0, 30))
        
        ctk.CTkFrame(display4, fg_color=fg, border_width=1, height=1, width=550).grid(row=0, column=0, sticky="n", pady=5) #top width setting (DO NOT REMOVE)
        
        ctk.CTkLabel(display4, text=f"Pending", text_color="black", font=("Ubuntu", 15, "bold"), anchor="w").grid(row=0, column=0, sticky="w", pady=(10, 10), padx=10)
        
        scroll1 = ctk.CTkScrollableFrame(display4, height=200, width=550, fg_color=fg)
        scroll1.grid(row=1, column=0, padx=1)
        
        
        
        
        
        ctk.CTkFrame(display4, fg_color=fg, border_width=1, height=1, width=550).grid(row=2, column=0, sticky="n", pady=5) #bottom width setting (DO NOT REMOVE)
        

        

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
    # - - - - - - - - - - - - - - - - 
        #Reminder   | ROW 1
    # - - - - - - - - - - - - - - - - 
   
        display5 = ctk.CTkFrame(mainFrame, fg_color="#ffffff", bg_color=BGpastel_blue, border_color=box_border_color, border_width=1, corner_radius=15)
        display5.grid(row=1, column=0, sticky="ns", padx=(600, 0), pady=(0, 30),rowspan=2)
        
        ctk.CTkFrame(display5, fg_color=fg, border_width=1, height=1, width=500).grid(row=0, column=0, sticky="n", pady=5) #width setting (DO NOT REMOVE)
        
        ctk.CTkLabel(display5, text=f"Reminder", text_color="black", font=("Ubuntu", 15, "bold"), anchor="w").grid(row=0, column=0, sticky="w", pady=(10, 10), padx=10)
        


        scroll1 = ctk.CTkScrollableFrame(display5, height=400, width=500, fg_color=fg)
        scroll1.grid(row=1, column=0, padx=1)
        
        
        
        
        
        ctk.CTkFrame(display5, fg_color=fg, border_width=1, height=1, width=500).grid(row=2, column=0, sticky="n", pady=5) #bottom width setting (DO NOT REMOVE)







# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
    # - - - - - - - - - - - - - - - 
        #Number of Books   | ROW 2
    # - - - - - - - - - - - - - - - 
        
        display1 = ctk.CTkFrame(mainFrame, fg_color="#ffffff", bg_color=BGpastel_blue, border_color=box_border_color, border_width=1, corner_radius=15)
        display1.grid(row=2, column=0, sticky="ns", padx=(0, 900), pady=(0, 30))

        ctk.CTkFrame(display1, fg_color=fg, border_width=1, height=1, width=260).grid(row=0, column=0, sticky="n", pady=5) #width setting (DO NOT REMOVE)
        
        ctk.CTkLabel(display1, text=f"Number of Books", text_color="black", font=("Ubuntu", 15, "bold"), anchor="w").grid(row=0, column=0, sticky="w", pady=(10, 10), padx=10)





# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
    # - - - - - - - - - - - - - - - - 
        #Accomplishments  | ROW 2
    # - - - - - - - - - - - - - - - - 
   
        display2 = ctk.CTkFrame(mainFrame, fg_color="#ffffff", bg_color=BGpastel_blue, border_color=box_border_color, border_width=1, corner_radius=15)
        display2.grid(row=2, column=0, sticky="ns", padx=(0, 300), pady=(0, 30))
        
        ctk.CTkFrame(display2, fg_color=fg, border_width=1, height=1, width=260).grid(row=0, column=0, sticky="n", pady=5) #width setting (DO NOT REMOVE)
        
        ctk.CTkLabel(display2, text=f"Accomplishments", text_color="black", font=("Ubuntu", 15, "bold"), anchor="w").grid(row=0, column=0, sticky="w", pady=(10, 10), padx=10)
        
        
        
        
        
        
        
        
        
        
        
        
        

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
    # # - - - - - - - - - - - - - - - - 
    #     #Number of Books   | ROW 2
    # # - - - - - - - - - - - - - - - - 
   
    #     display3 = ctk.CTkFrame(mainFrame, fg_color="#ffffff", bg_color=bg, height=200, border_color=box_border_color, border_width=1, corner_radius=15)
    #     display3.grid(row=2, column=0, sticky="e", padx=(0, 70), pady=(0, 30))
        
    #     ctk.CTkFrame(display3, fg_color=box_border_color, border_width=1, height=1, width=350).grid(row=0, column=0, sticky="n", padx=10) #width setting (DO NOT REMOVE)
        
    #     ctk.CTkLabel(display3, text=f"Number of Books", text_color="black", font=("Ubuntu", 15, "bold"), anchor="w").grid(row=0, column=0, sticky="w", pady=(10, 70), padx=10)
        

    
    
    
    
    
    
    
    
    
    
    
    
    