import tkinter as tk
import customtkinter as ctk
from PIL import Image
from utils.resource_path import resource_path  # Make sure this exists in your project


class ShowDashboardPage(ctk.CTkFrame):
    def __init__(self, master, backend):
        super().__init__(master, fg_color="#f0f0f0")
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
        # Clear any previous frames
        self.clear_frame()
        # Colors
        profile_color = "#DBDBDB"
        bg = "#ffffff"
        # Main frame
        mainFrame = ctk.CTkFrame(self, fg_color="#ffffff", height=400)
        mainFrame.pack(fill="y", expand=True)

        # width settings (DO NOT REMOVE)
        ctk.CTkFrame(mainFrame, fg_color="#ffffff", height=1, width=1300, border_width=1).grid(row=0, column=0, sticky="n")

        # Profile frame
        profileFrame = ctk.CTkFrame(mainFrame, fg_color=profile_color)
        profileFrame.grid(row=0, column=0, padx=70, pady=30, sticky="ew")

        # Profile picture
        openf_pfp = Image.open(resource_path("assets/images/user.png"))
        pfp_img = ctk.CTkImage(light_image=openf_pfp, dark_image=openf_pfp, size=(180, 180))
        pfp_label = ctk.CTkLabel(profileFrame, image=pfp_img, text="")
        pfp_label.grid(row=0, column=0, padx=20, pady=20)

        # self.firstname = self.backend.firstname
        self.user = self.backend.current_user
        print(self.user)
        name_label = ctk.CTkLabel(profileFrame, text=f"Mabuhay! {self.user}", text_color="black", font=("Ubuntu", 45), anchor="w")
        name_label.grid(row=0, column=1, sticky="s", pady=(20, 70), padx=10)
        
        
        
        box_border_color = "#CFCFCF"

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
   
        display1 = ctk.CTkFrame(mainFrame, fg_color="#ffffff", bg_color=bg, height=200, border_color=box_border_color, border_width=1)
        display1.grid(row=1, column=0, sticky="w", padx=(70, 0), pady=(0, 30))

        ctk.CTkFrame(display1, fg_color=box_border_color, border_width=1, height=1, width=350).grid(row=0, column=0, sticky="n", padx=5) #width setting (DO NOT REMOVE)
        
        ctk.CTkLabel(display1, text=f"Missing Tasks", text_color="black", font=("Ubuntu", 15, "bold"), anchor="w").grid(row=0, column=0, sticky="w", pady=(20, 70), padx=10)




# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
   
        display2 = ctk.CTkFrame(mainFrame, fg_color="#ffffff", bg_color=bg, height=200, border_color=box_border_color, border_width=1)
        display2.grid(row=1, column=0, pady=(0, 30))
        
        ctk.CTkFrame(display2, fg_color=box_border_color, border_width=1, height=1, width=350).grid(row=0, column=0, sticky="n", padx=5) #width setting (DO NOT REMOVE)
        
        ctk.CTkLabel(display2, text=f"Completed Tasks", text_color="black", font=("Ubuntu", 15, "bold"), anchor="w").grid(row=0, column=0, sticky="w", pady=(20, 70), padx=10)
        
        
        
        

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
   
        display3 = ctk.CTkFrame(mainFrame, fg_color="#ffffff", bg_color=bg, height=200, border_color=box_border_color, border_width=1)
        display3.grid(row=1, column=0, sticky="e", padx=(0, 70), pady=(0, 30))
        
        ctk.CTkFrame(display3, fg_color=box_border_color, border_width=1, height=1, width=300).grid(row=0, column=0, sticky="n", padx=5) #width setting (DO NOT REMOVE)
        
        ctk.CTkLabel(display3, text=f"Number of Books", text_color="black", font=("Ubuntu", 15, "bold"), anchor="w").grid(row=0, column=0, sticky="w", pady=(20, 70), padx=10)
        
        
        

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
   
        display4 = ctk.CTkFrame(mainFrame, fg_color="#ffffff", bg_color=bg, height=400, border_color=box_border_color, border_width=1)
        display4.grid(row=2, column=0, sticky="w", padx=(70, 0), pady=(0, 30))
        
        ctk.CTkFrame(display4, fg_color=box_border_color, border_width=1, height=1, width=550).grid(row=0, column=0, sticky="n", padx=5) #width setting (DO NOT REMOVE)
        
        ctk.CTkLabel(display4, text=f"Assigned", text_color="black", font=("Ubuntu", 15, "bold"), anchor="w").grid(row=0, column=0, sticky="w", pady=(20, 70), padx=10)

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
   
        display5 = ctk.CTkFrame(mainFrame, fg_color="#ffffff", bg_color=bg, height=400, border_color=box_border_color, border_width=1)
        display5.grid(row=2, column=0, sticky="e", padx=(0, 70), pady=(0, 30))
        
        ctk.CTkFrame(display5, fg_color=box_border_color, border_width=1, height=1, width=550).grid(row=0, column=0, sticky="n", padx=5) #width setting (DO NOT REMOVE)
        
        ctk.CTkLabel(display5, text=f"Tomorrow's Due", text_color="black", font=("Ubuntu", 15, "bold"), anchor="w").grid(row=0, column=0, sticky="w", pady=(20, 70), padx=10)
        

    