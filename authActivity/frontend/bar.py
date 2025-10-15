#standard library
import tkinter as tk

#third-party
import customtkinter as ctk
from PIL import Image
from utils.resource_path import resource_path

#local imports
#from authActivity.frontend.main_content.page_content import PageContent

from authActivity.frontend.main_content.show_dashboard_page import ShowDashboardPage
from authActivity.frontend.main_content.show_schedule_page import ShowSchedulePage
from authActivity.frontend.main_content.show_to_do_page import ShowToDoPage
from authActivity.frontend.main_content.show_calendar_page import ShowCalendarPage
from authActivity.frontend.main_content.about_us_page import ShowAboutUsPage




class Bar(tk.Frame):
    def __init__(self, master, backend, on_logout,):
        super().__init__(master, bg="#f5f5f5")
        self.current_frame = None
        self.on_logout = on_logout
        self.backend = backend
        self.expand_left = 0
        self.change_btn = None
        # self.authActivity.auth_window = auth_window 

        
        #background frame
        self.backFrame = tk.Frame(self, bg="#333333", borderwidth=1, relief="raised")
        self.backFrame.pack(fill="both", expand=True)
        #topbar frame
        self.topbarFrame = tk.Frame(self.backFrame, bg="#ffffff", borderwidth=1, relief="raised", pady=5)
        self.topbarFrame.pack(fill="x", side="top")
        self.topbarFrame.pack_propagate(False)
        
        #left sidebar frame
        self.left_sidebarFrame = tk.Frame(self.backFrame, bg="#ffffff", borderwidth=1, relief="raised", padx=10)
        self.left_sidebarFrame.pack(fill="y", side="left")
        self.left_sidebarFrame.pack_propagate(False)
        
        # subtle shadow line beside the sidebar
        self.sidebar_shadow = ctk.CTkFrame(self.backFrame, fg_color="#d9d9d9", width=3, corner_radius=0)
        self.sidebar_shadow.pack(fill="y", side="left")
       
        #content frame
        self.contentFrame = tk.Frame(self.backFrame, bg="#e0e0e0", borderwidth=1, relief="raised")
        self.contentFrame.pack(fill="both", side="right", expand=True)
        
        #self.page_content = PageContent(self.contentFrame, backend=backend)
        
        self.show_dashboard_page = ShowDashboardPage(self.contentFrame, backend=backend, calendar_page=None)
        self.show_schedule_page = ShowSchedulePage(self.contentFrame, backend=backend)
        self.show_to_do_page = ShowToDoPage(self.contentFrame, backend=backend)
        self.show_calendar_page = ShowCalendarPage(self.contentFrame,backend=backend,show_notification=self.show_notification)
        self.about_us_page = ShowAboutUsPage(self.contentFrame, backend=backend)
        
        self.active_page = self.show_dashboard_page
        self.active_page.pack(fill="both", expand=True)
              
# initializing ↑ ↑ ↑ ↑ ↑  - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
        
    def clear_all(self):
        # Clear left sidebar
        for widget in self.left_sidebarFrame.winfo_children():
            widget.destroy()
        #Clear topbar
        for widget in self.topbarFrame.winfo_children():
            widget.destroy()
        # Clear content
        # for widget in self.page_content.winfo_children():
        #     widget.destroy()
            
        self.show_dashboard_page.show_dashboard() #to show dashboard
        self.current_frame = None     
        
    def handle_logout(self):
        
        self.backend.logout_user()
        if self.on_logout: # fire callback
            self.on_logout() 
              
    def expand_menu(self):  
        if self.expand_left == 0:
            self.expand_left = 1  
        elif self.expand_left == 1:
            self.expand_left = 0

        for widget in self.left_sidebarFrame.winfo_children():
            widget.destroy()  
            
        self.bar_leftFrame()
    
    def change_header(self, title):
        self.header_title.configure(text=f"|  {title}")
        
    def change_page(self, text, method_name):
        
        self.active_page.pack_forget()
        
        if text == "Dashboard":
            self.show_dashboard_page.pack(fill="both", expand=True)
            self.show_dashboard_page.show_page(method_name)
            self.active_page = self.show_dashboard_page
        elif text == "Schedule":
            self.show_schedule_page.pack(fill="both", expand=True)
            self.show_schedule_page.show_page(method_name)
            self.active_page = self.show_schedule_page
        elif text == "To Do":
            self.show_to_do_page.pack(fill="both", expand=True)
            self.show_to_do_page.show_page(method_name)
            self.active_page = self.show_to_do_page
        elif text == "Calendar":
            self.show_calendar_page.pack(fill="both", expand=True)
            self.show_calendar_page.show_page(method_name)
            self.active_page = self.show_calendar_page
        elif text == "About Us":
            self.about_us_page.pack(fill="both", expand=True)
            self.about_us_page.show_page()(method_name)
            self.active_page = self.about_us_page
    def change_topbar_btn(self, btn_name):
        if btn_name == "Dashboard":
            self.create_btn.configure(image=None, text="")
        elif btn_name == "Personal Information":
            self.create_btn.configure(image=self.topbar_btn_icons[0], text="Edit")
        elif btn_name == "Schedule":
            self.create_btn.configure(image=self.topbar_btn_icons[1], text="Add", command=self.show_schedule_page.show_popup_schedule)
        elif btn_name == "To Do":
            self.create_btn.configure(image=self.topbar_btn_icons[2], text="Add", command=lambda: self.show_to_do_page.create_task("create"))
        elif btn_name == "Calendar":
            self.create_btn.configure(image=self.topbar_btn_icons[3], text="Add")
        elif btn_name == "About Us":
            self.create_btn.configure(image=self.topbar_btn_icons[4], text="Add")

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
        
    def on_settings(self):
        # If settings frame already visible → hide it
        if hasattr(self, "settings_visible") and self.settings_visible:
            if hasattr(self, "settingsFrame"):
                self.settingsFrame.place_forget()
            self.settings_visible = False
            return
        
        # Otherwise show it
        self.settings_visible = True

        # Load icons safely
        try:
            logout_icon = Image.open(resource_path("assets/images/sidebar_icons/logout.png"))
            logout = ctk.CTkImage(light_image=logout_icon, dark_image=logout_icon, size=(20,20))

            settings_icon = Image.open(resource_path("assets/images/sidebar_icons/settings.png"))
            settings_img = ctk.CTkImage(light_image=settings_icon, dark_image=settings_icon, size=(20,20))
        except Exception as e:
            print("⚠️ Icon load error:", e)
            logout = None
            settings_img = None

        # Create small white settings box (make sure it's visible)
        self.settingsFrame = ctk.CTkFrame(self.backFrame, fg_color="#ffffff", bg_color="#ffffff", corner_radius=12)
        self.settingsFrame.place(relx=0.011, rely=0.83, anchor="nw")

        # Change Password button
        ctk.CTkButton(
            self.settingsFrame,
            image=settings_img,
            text="    Change Password",
            text_color="black",
            fg_color="#f5f5f5",
            border_width=1,
            corner_radius=10,
            font=("Ubuntu", 12, "bold"),
            anchor="w",
            cursor="hand2",
            hover_color="#E7E7E7",
            width=180,
            height=40,
            command=self.handle_change_password
        ).pack(padx=2, pady=(6,4))

        # Logout button
        ctk.CTkButton(
            self.settingsFrame,
            image=logout,
            text="    Logout",
            text_color="black",
            fg_color="#f5f5f5",
            border_width=1,
            corner_radius=10,
            font=("Ubuntu", 12, "bold"),
            anchor="w",
            cursor="hand2",
            hover_color="#E7E7E7",
            width=180,
            height=40,
            command=self.handle_logout
        ).pack(padx=2, pady=(4,8))


    def handle_change_password(self):
        # self.clear_frame()

        # # === BACKGROUND FRAME ===
        # backFrame = ctk.CTkFrame(self, fg_color="#ECF4FF", width=10, height=520, corner_radius=20)
        # backFrame.place(relx=0.97, rely=0.60)
        # backFrame.pack(expand=True, fill="both")
        # backFrame.pack_propagate(False)

        # leftFrame = ctk.CTkFrame(backFrame, fg_color="#ECF4FF", corner_radius=0)
        # leftFrame.place(relx=0.0, rely=0.5, relheight=1.0, relwidth=0.999, anchor="w")

        # original_img = Image.open(resource_path("assets/images/bg1.png"))
        # bg_image = ctk.CTkImage(light_image=original_img, size=(1500, 900))
        # bg_label = ctk.CTkLabel(leftFrame, text="", image=bg_image)
        # bg_label.place(relx=0.5, rely=0.5, anchor="center")

        # def resize_bg(event):
        #     new_w, new_h = event.width, event.height
        #     resized = original_img.resize((new_w, new_h))
        #     new_ctk_img = ctk.CTkImage(light_image=resized, size=(new_w, new_h))
        #     bg_label.configure(image=new_ctk_img)
        #     bg_label.image = new_ctk_img

        # leftFrame.bind("<Configure>", resize_bg)

        # # === RIGHT FRAME (Change Password) ===
        # rightFrame = ctk.CTkFrame(
        #     backFrame,
        #     fg_color="#ffffff",
        #     border_width=2,
        #     border_color="#9D9D9D",
        #     corner_radius=45,
        # )
        # rightFrame.place(relx=0.71, rely=0.60, relheight=1.0, relwidth=0.40, anchor="e")

        # # === HEADINGS ===
        # tk.Label(
        #     rightFrame,
        #     text="Change Password",
        #     bg="#ffffff",
        #     font=("Ubuntu", 30, "bold"),
        #     fg="#2d3748",
        # ).place(relx=0.20, rely=0.15)

        # tk.Label(
        #     rightFrame,
        #     text="Update your account credentials",
        #     bg="#ffffff",
        #     font=("Arial", 15),
        #     fg="#718096",
        # ).place(relx=0.26, rely=0.22)

        # # === CURRENT PASSWORD ===
        # tk.Label(
        #     rightFrame,
        #     text="Current Password",
        #     bg="#ffffff",
        #     font=("Ubuntu", 12, "bold"),
        #     fg="#4a5568",
        # ).place(relx=0.26, rely=0.30)

        # current_pw_frame = ctk.CTkFrame(
        #     rightFrame,
        #     fg_color="#ffffff",
        #     border_width=2,
        #     border_color="#d1d1d1",
        #     corner_radius=30,
        #     width=313,
        #     height=45,
        # )
        # current_pw_frame.place(relx=0.24, rely=0.33)

        # self.current_password_entry = ctk.CTkEntry(
        #     current_pw_frame,
        #     border_width=0,
        #     font=("Arial", 14, "italic"),
        #     placeholder_text="Enter Current Password",
        #     placeholder_text_color="#a8a8a8",
        #     text_color="black",
        #     fg_color="#ffffff",
        #     show="●",
        #     width=275,
        #     height=45,
        #     corner_radius=30,
        # )
        # self.current_password_entry.place(x=0, y=0)

        # self.toggle_btn_current = ctk.CTkButton(
        #     current_pw_frame,
        #     text="👁",
        #     width=30,
        #     height=30,
        #     fg_color="#ffffff",
        #     text_color="#4a5568",
        #     font=("Arial", 14),
        #     hover_color="#f0f0f0",
        #     corner_radius=30,
        #     command=lambda: self.toggle_password_visibility(self.current_password_entry, self.toggle_btn_current),
        # )
        # self.toggle_btn_current.place(relx=0.85, rely=0.14)

        # # === NEW PASSWORD ===
        # tk.Label(
        #     rightFrame,
        #     text="New Password",
        #     bg="#ffffff",
        #     font=("Ubuntu", 12, "bold"),
        #     fg="#4a5568",
        # ).place(relx=0.26, rely=0.42)

        # new_pw_frame = ctk.CTkFrame(
        #     rightFrame,
        #     fg_color="#ffffff",
        #     border_width=2,
        #     border_color="#d1d1d1",
        #     corner_radius=30,
        #     width=313,
        #     height=45,
        # )
        # new_pw_frame.place(relx=0.24, rely=0.45)

        # self.new_password_entry = ctk.CTkEntry(
        #     new_pw_frame,
        #     border_width=0,
        #     font=("Arial", 14, "italic"),
        #     placeholder_text="Enter New Password",
        #     placeholder_text_color="#a8a8a8",
        #     text_color="black",
        #     fg_color="#ffffff",
        #     show="●",
        #     width=275,
        #     height=45,
        #     corner_radius=30,
        # )
        # self.new_password_entry.place(x=0, y=0)

        # self.toggle_btn_new = ctk.CTkButton(
        #     new_pw_frame,
        #     text="👁",
        #     width=30,
        #     height=30,
        #     fg_color="#ffffff",
        #     text_color="#4a5568",
        #     font=("Arial", 14),
        #     hover_color="#f0f0f0",
        #     corner_radius=30,
        #     command=lambda: self.toggle_password_visibility(self.new_password_entry, self.toggle_btn_new),
        # )
        # self.toggle_btn_new.place(relx=0.85, rely=0.14)

        # # === CONFIRM NEW PASSWORD ===
        # tk.Label(
        #     rightFrame,
        #     text="Confirm New Password",
        #     bg="#ffffff",
        #     font=("Ubuntu", 12, "bold"),
        #     fg="#4a5568",
        # ).place(relx=0.26, rely=0.54)

        # confirm_pw_frame = ctk.CTkFrame(
        #     rightFrame,
        #     fg_color="#ffffff",
        #     border_width=2,
        #     border_color="#d1d1d1",
        #     corner_radius=30,
        #     width=313,
        #     height=45,
        # )
        # confirm_pw_frame.place(relx=0.24, rely=0.57)

        # self.confirm_password_entry = ctk.CTkEntry(
        #     confirm_pw_frame,
        #     border_width=0,
        #     font=("Arial", 14, "italic"),
        #     placeholder_text="Confirm New Password",
        #     placeholder_text_color="#a8a8a8",
        #     text_color="black",
        #     fg_color="#ffffff",
        #     show="●",
        #     width=275,
        #     height=45,
        #     corner_radius=30,
        # )
        # self.confirm_password_entry.place(x=0, y=0)

        # self.toggle_btn_confirm = ctk.CTkButton(
        #     confirm_pw_frame,
        #     text="👁",
        #     width=30,
        #     height=30,
        #     fg_color="#ffffff",
        #     text_color="#4a5568",
        #     font=("Arial", 14),
        #     hover_color="#f0f0f0",
        #     corner_radius=30,
        #     command=lambda: self.toggle_password_visibility(self.confirm_password_entry, self.toggle_btn_confirm),
        # )
        # self.toggle_btn_confirm.place(relx=0.85, rely=0.14)

        # # === SUBMIT BUTTON ===
        # ctk.CTkButton(
        #     rightFrame,
        #     command=self.handle_change_password,
        #     text="Update Password",
        #     text_color="white",
        #     font=("Arial", 15),
        #     hover_color="#00145d",
        #     width=170,
        #     height=45,
        #     fg_color="#354eab",
        #     cursor="hand2",
        #     corner_radius=35,
        # ).place(relx=0.36, rely=0.72)

        # # === GO BACK TO DASHBOARD OR LOGIN ===
        # tk.Label(rightFrame, text="Want to go back?", bg="#ffffff", fg="#718096", font=("Arial", 10)).place(relx=0.34, rely=0.78)
        # back_label = tk.Label(rightFrame, text="Cancel", bg="#ffffff", fg="#354eab", font=("Arial", 10, "bold"), cursor="hand2")
        # back_label.place(relx=0.54, rely=0.78)
        # back_label.bind("<Enter>", lambda e: back_label.config(font=("Arial", 10, "bold", "underline")))
        # back_label.bind("<Leave>", lambda e: back_label.config(font=("Arial", 10, "bold")))
        # back_label.bind("<Button-1>", self.switch_to_dashboard)

        # self.confirm_password_entry.bind("<Return>", self.handle_change_password)
        # self.master.bind("<Escape>", lambda e: self.switch_to_dashboard())

        # self.current_frame = backFrame
        pass

        

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
         
    def bar_topFrame(self):
        self.clear_all()
        #colors
        btn_color = "#ffffff"
        hover = "#E7E7E7"
        #menu image
        menu_icon = Image.open(resource_path("assets/images/topbar_icons/menu.png"))
        picture = ctk.CTkImage(light_image=menu_icon, dark_image=menu_icon, size=(20, 20))
        #button
        menu_btn = ctk.CTkButton(self.topbarFrame, image=picture, text="", fg_color=btn_color, height=30, width=30, hover_color=hover,
                                cursor="hand2", command=lambda: self.after(100, self.expand_menu))
        menu_btn.grid(row=0, column=0, padx=(15, 0), pady=10)
        
        #text
        design_logo = ctk.CTkLabel(self.topbarFrame, text="Logo/Design", text_color="black", font=("Ubuntu", 20, "bold"), 
                                   fg_color=btn_color, height=30, width=30)
        design_logo.grid(row=0, column=1, padx=(15, 20))
        
        #display page content name
        self.header_title = ctk.CTkLabel(self.topbarFrame, text="|  Dashboard", text_color="black", font=("Ubuntu", 20, "bold"))
        self.header_title.grid(row=0, column=2, padx=13)
        
        
        #pencil image
        openf_pencil = Image.open(resource_path("assets/images/main_contents/personal_information_icons/create1.png"))
        pencil_img = ctk.CTkImage(light_image=openf_pencil, dark_image=openf_pencil, size=(25, 25))
        #clock image
        openf_to_do = Image.open(resource_path("assets/images/main_contents/schedule_icons/clock.png"))
        to_do_img = ctk.CTkImage(light_image=openf_to_do, dark_image=openf_to_do, size=(28, 28))
        #check list image
        openf_clock = Image.open(resource_path("assets/images/main_contents/to_do_icons/check_list.png"))
        clock_img = ctk.CTkImage(light_image=openf_clock, dark_image=openf_clock, size=(28, 28))
        #planner image
        openf_plan = Image.open(resource_path("assets/images/main_contents/calendar_icons/planner.png"))
        plan_img = ctk.CTkImage(light_image=openf_plan, dark_image=openf_plan, size=(28, 28))
        
        self.topbar_btn_icons = [pencil_img, to_do_img, clock_img, plan_img]
        
        #bell image
        notify_icon = Image.open(resource_path("assets/images/topbar_icons/notification.png"))
        picture1 = ctk.CTkImage(light_image=notify_icon, dark_image=notify_icon, size=(28, 28))
        #button
        notify_btn = ctk.CTkButton(self.topbarFrame, image=picture1, text="", fg_color=btn_color, height=40, width=30, hover_color=hover,
                                cursor="hand2", command=self.expand_notification)
        notify_btn.pack(side="right", padx=(0, 20))   
        
            
        self.create_btn = ctk.CTkButton(self.topbarFrame, image=None, text="", text_color="black", fg_color=btn_color, height=40, width=30, 
                                   hover_color=hover, font=("Ubuntu", 15, "bold"),cursor="hand2", compound="right", command=None)
        self.create_btn.pack(side="right", padx=(0, 7))
        
        self.bar_leftFrame()
        
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
           
    def bar_leftFrame(self):
        #colors
        btn_color = "#ffffff"
        hover = "#E7E7E7"
        design = ctk.CTkLabel(self.left_sidebarFrame, text="", height=1)
        design.grid(row=0, column=0)
        
        settings_icon = Image.open(resource_path("assets/images/sidebar_icons/settings1.png"))
        sett_icon = ctk.CTkImage(light_image=settings_icon, dark_image=settings_icon, size=(20,20)) 
           
        button_names = [
            ("Dashboard", "show_dashboard"),
            ("Schedule", "show_schedule"),
            ("To Do", "show_to_do"),
            ("Calendar", "show_calendar"),
            ("About us", "show_about_us"),
        ]
        icons = [
            "assets/images/sidebar_icons/home1.png",
            "assets/images/sidebar_icons/schedule2.png",
            "assets/images/sidebar_icons/to-do-list1.png",
            "assets/images/sidebar_icons/calendar1.png",
             "assets/images/sidebar_icons/about_us.png",
        ]
        index = 0
        for text, method_name in button_names:
            icon_img = Image.open(resource_path(icons[index]))
            picture = ctk.CTkImage(light_image=icon_img, dark_image=icon_img, size=(20, 20))
            if self.expand_left == 0:
                #left sidebar icons only
                btn = ctk.CTkButton(self.left_sidebarFrame, image=picture, text=f"", hover_color=hover, 
                                width=40, height=40,
                                fg_color=btn_color, anchor="w", command=lambda m=method_name, t=text: (
                                    self.after(200, lambda: self.change_page(t, m)),                                    
                                    self.after(300, lambda: self.change_header(t)),
                                    self.after(300, lambda: self.change_topbar_btn(t))
                                    )
                                )
                btn.grid(row=index + 1, column=0, padx=5, pady=(0, 10)) 
                
                
            elif self.expand_left == 1:
                #left sidebar icons with text
                btn = ctk.CTkButton(self.left_sidebarFrame, image=picture, text=f"    {text}", text_color="black", hover_color=hover, 
                                width=180, height=40, cursor="hand2",
                                fg_color=btn_color, anchor="w", command=lambda m=method_name, t=text: (
                                    self.after(200, lambda: self.change_page(t, m)),                                    
                                    self.after(300, lambda: self.change_header(t)),
                                    self.after(300, lambda: self.change_topbar_btn(t))
                                    )
                                )
                btn.grid(row=index + 1, column=0, padx=10, pady=(0, 10)) 
            index += 1
    
        if self.expand_left == 0:
            #icon only
            ctk.CTkButton(self.left_sidebarFrame, image=sett_icon, text="", text_color="black", cursor="hand2",
                                    fg_color=btn_color, hover_color=hover, width=180, height=40, anchor="w",
                command=self.on_settings).pack(padx=5, pady=20, side="bottom")
        else:
            #icon with text
            ctk.CTkButton(self.left_sidebarFrame, image=sett_icon, text="    Settings", text_color="black", cursor="hand2",
                                fg_color=btn_color, hover_color=hover, width=180, height=40, anchor="w",
            command=self.on_settings).pack(padx=5, pady=20, side="bottom")
        
        

    
        self.current_frame = self.backFrame
        
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
    def expand_notification(self):
        color0 = "#E7E7E7"
        if hasattr(self, "notification_visible") and self.notification_visible:
            # hide
            self.notificationFrame.place_forget()
            self.notification_visible = False
        else:
            # show
            if not hasattr(self, "notificationFrame") or self.notificationFrame is None:
                self.notificationFrame = ctk.CTkFrame(self.backFrame, fg_color=color0, bg_color="#ffffff", corner_radius=10, border_color="#8B8989", border_width=1,)
                ctk.CTkLabel(self.notificationFrame, text="Notifications", text_color="black", font=("Ubunto", 15, "bold"), width=350,
                             anchor="w").pack(padx=(20, 5), pady=5)
                
                notification_scrl = ctk.CTkScrollableFrame(self.notificationFrame, fg_color=color0, width=346, height=400)
                notification_scrl.pack(side="top", expand=True)
                #When there's no notification
                ctk.CTkLabel(notification_scrl, text="No Notifications", text_color="#8B8989", font=("Ubuntu", 12)).pack(pady=100)
        
                ctk.CTkLabel(self.notificationFrame, text="").pack(pady=2) #spacing
            self.notificationFrame.place(relx=1.0, rely=0.0, anchor="ne", y=55, x=-20)
            self.notification_visible = True
            
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
    def show_notification(self, message):
        # --- Make sure the notification panel exists ---
        if not hasattr(self, "notificationFrame") or self.notificationFrame is None:
            # Create the frame if it's not yet created
            self.notificationFrame = ctk.CTkFrame(
                self.backFrame,
                fg_color="#E7E7E7",
                bg_color="#ffffff",
                corner_radius=10,
                border_color="#8B8989",
                border_width=1,
            )

            ctk.CTkLabel(
                self.notificationFrame,
                text="Notifications",
                text_color="black",
                font=("Ubuntu", 15, "bold"),
                width=350,
                anchor="w"
            ).pack(padx=(20, 5), pady=5)

            # Scrollable frame for notifications
            self.notification_scrl = ctk.CTkScrollableFrame(
                self.notificationFrame,
                fg_color="#E7E7E7",
                width=346,
                height=400
            )
            self.notification_scrl.pack(side="top", expand=True)

            self.notificationFrame.place(relx=1.0, rely=0.0, anchor="ne", y=55, x=-20)
            self.notification_visible = True

        # --- If notification scroll frame doesn’t exist, create it ---
        if not hasattr(self, "notification_scrl"):
            self.notification_scrl = ctk.CTkScrollableFrame(
                self.notificationFrame, fg_color="#E7E7E7", width=346, height=400
            )
            self.notification_scrl.pack(side="top", expand=True)

        # --- Remove "No Notifications" placeholder if it exists ---
        for child in self.notification_scrl.winfo_children():
            if isinstance(child, ctk.CTkLabel) and child.cget("text") == "No Notifications":
                child.destroy()

        # --- Add the actual message ---
        notif_label = ctk.CTkLabel(
            self.notification_scrl,
            text=message,
            fg_color="#FFFFFF",
            text_color="#000000",
            corner_radius=6,
            wraplength=300,
            justify="left",
            anchor="w"
        )
        notif_label.pack(pady=5, padx=10, fill="x")

        # --- Auto-show the notification panel if hidden ---
        if not getattr(self, "notification_visible", False):
            self.notificationFrame.place(relx=1.0, rely=0.0, anchor="ne", y=55, x=-20)
            self.notification_visible = True

    def clear_frame(self):
        """Clears only the content area."""
        for widget in self.contentFrame.winfo_children():
            widget.destroy()
