import tkinter as tk
import customtkinter as ctk
from PIL import Image
from utils.resource_path import resource_path # Make sure this exists in your project

class ShowAboutUsPage(ctk.CTkFrame):
    def __init__(self, master, backend):
        super().__init__(master, fg_color="#f0f0f0")
        self.current_frame = None
        self.backend = backend


    def show_page(self, name):
        if name == "show_about_us":
            self.show_about_us()

    def clear_frame(self):
        for widget in self.winfo_children():
 
            widget.destroy()
        self.current_frame = None




    def show_about_us(self):
        # Clear any previous frames
        self.clear_frame()
        # Colors
        profile_color = "#DBDBDB"
        bg = "#ffffff"
        fg = "#ffffff"
        FGlightgrey = "#f0f0f0"
        BGlightgrey = "#f0f0f0"
        
        # === MAIN CONTAINER ===
        backFrame = ctk.CTkFrame(self,
        fg_color="#ECF4FF",
        width=10,
        height=520,
        corner_radius=20,
        )
        backFrame.pack(expand=True, fill="both")
        backFrame.pack_propagate(False)
       
       
    # === LEFT PANEL ===
        leftFrame = ctk.CTkFrame(
        backFrame,
        fg_color="#ECF4FF",
        corner_radius=0,
        )
        leftFrame.place(relx=0.0, rely=0.5, relheight=1.0, relwidth=0.68, anchor="w")
       
        # background image
        original_img = Image.open(resource_path("assets/images/bg.png"))
        bg_image = ctk.CTkImage(light_image=original_img, size=(1280, 900))
        bg_label = ctk.CTkLabel(leftFrame, text="", image=bg_image)
        bg_label.place(relx=0.5, rely=4, anchor="center")
        # Main frame
        mainFrame = ctk.CTkFrame(self, fg_color=FGlightgrey, height=400)
        mainFrame.pack(fill="y", expand=True)

        # # width settings (DO NOT REMOVE)
        # ctk.CTkFrame(mainFrame, fg_color=FGlightgrey, height=1, width=1100, border_width=1).grid(row=0, column=0, sticky="n")

        # # About Us frame
        # aboutUsFrame = ctk.CTkFrame(mainFrame, fg_color=FGlightgrey)
        # aboutUsFrame.grid(row=0, column=0, padx=70, pady=0, sticky="ew")

        # # About Us content
        # about_label = ctk.CTkLabel(aboutUsFrame, text="About Us", font=ctk.CTkFont(size=24, weight="bold"))
        # about_label.grid(row=0, column=0, padx=20, pady=20)

        # info_text = (
        #     "Welcome to our Schedule Management System!\n\n"
        #     "Our mission is to help you organize your tasks and manage your time effectively.\n"
        #     "With our user-friendly interface and powerful features, you can easily create,\n"
        #     "view, and manage your schedules and to-do lists.\n\n"
        #     "We are committed to providing you with the best experience possible.\n"
        #     "If you have any questions or feedback, please don't hesitate to reach out to us.\n\n"
        #     "Thank you for choosing our Schedule Management System!"
        # )

        # info_label = ctk.CTkLabel(aboutUsFrame, text=info_text, font=ctk.CTkFont(size=14), justify="left", text_color="black")
        # info_label.grid(row=1, column=0, padx=20, pady=10)

