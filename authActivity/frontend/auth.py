#standard library
import tkinter as tk

#third-party
import customtkinter as ctk
from PIL import ImageTk, Image

#local imports
from authActivity.backend.UserAccount import UserAccount


class Auth(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bg="#f5f5f5")
        self.user = UserAccount()

        self.pack(fill="both", expand=True)

        self.notif_label = ctk.CTkLabel(
            self,
            text="",
            fg_color='transparent',  
            text_color="#000000",
            font=("Arial", 11),
            padx=20,
            pady=12,
            corner_radius=5
        )
        self.notif_label.place(relx=1.0, rely=-0.0, anchor="ne", y=10, x=-10)

        self.current_frame = None
    
        
        self.show_dashboard()

    def show_notif(self, message):
        if message:
            self.notif_label.configure(text=message, fg_color="#ffffff")  
            self.notif_label.lift()
            self.after(3000, self.clear_notif)
        else:
            self.clear_notif()

    def clear_notif(self):
        self.notif_label.configure(text="", fg_color='transparent')

    def clear_frame(self):
        if self.current_frame is not None:
            self.current_frame.destroy()
            self.current_frame = None

    def switch_to_login(self, event=None):
        self.show_login()

    def switch_to_register(self, event=None):
        self.show_register()

    def handle_login(self, event=None):
        username = self.username_entry.get()
        password = self.password_entry.get()
        message = self.user.login(username, password)
        self.show_notif(message) 
   
        if message == "Login successful":
            self.show_dashboard()  

    def handle_register(self, event=None):
        username = self.username_entry.get()
        password = self.password_entry.get()
        message = self.user.register(username, password)
        self.show_notif(message)  
    
    def handle_forgot_password(self, event=None):
        username = self.forgot_username_entry.get()
        new_pass = self.new_password_entry.get()
        confirm_pass = self.confirm_password_entry.get()

        message = self.user.forgot_password(username, new_pass, confirm_pass)
        self.show_notif(message)

        if message == "Password successfully updated!":
            self.switch_to_login()
    
    def show_register(self):
        self.clear_frame()
        
        backFrame = tk.Frame(self, bg="#ffffff", width=700, height=500, borderwidth=1, relief="raised")
        backFrame.place(relx=0.5, rely=0.5, anchor="center")
        backFrame.pack_propagate(False)
        
        
        leftFrame = tk.Frame(backFrame, bg="#333333", padx=57, pady=0) #, borderwidth=1, relief="solid"
        leftFrame.place(relx=0.0, rely=0.5, relheight=1.0, anchor="w") # relwidth=0.8
        
        tk.Label(leftFrame, text="mag-design ta", bg="#ffffff",
                 font=("Arial", 22, "bold"), fg="#2d3748").grid(row=0, column=0)
        
        rightFrame = tk.Frame(backFrame, bg="#ffffff", padx=40, pady=0) #, borderwidth=1, relief="solid"
        rightFrame.place(relx=1.0, rely=0.5, relheight=1.0, anchor="e") # relwidth=0.8

        tk.Label(rightFrame, text="Create Account", bg="#ffffff",
                 font=("Arial", 22, "bold"), fg="#2d3748").grid(row=0, column=0, pady=(40, 0))
        tk.Label(rightFrame, text="Sign in to continue", bg="#ffffff",
                 font=("Arial", 10), fg="#718096").grid(row=1, column=0, pady=0)

        tk.Label(rightFrame, text="Username", bg="#ffffff",
                 font=("Arial", 10), fg="#4a5568", anchor="w").grid(row=2, column=0, pady=(20, 0), sticky="w")
        self.username_entry = ctk.CTkEntry(
            rightFrame, border_width=1, border_color="#e6e6e6", font=("Arial", 13),
            placeholder_text="Enter Username", placeholder_text_color="#a8a8a8",
            text_color="black", fg_color="#ffffff", width=300, height=45
        )
        self.username_entry.grid(row=3, column=0, pady=0, sticky="w")

        tk.Label(rightFrame, text="Password", bg="#ffffff",
                 font=("Arial", 10), fg="#4a5568", anchor="w").grid(row=4, column=0, pady=(20, 0), sticky="w")
        self.password_entry = ctk.CTkEntry(
            rightFrame, border_width=1, border_color="#e6e6e6", font=("Arial", 13),
            placeholder_text="Enter Password", placeholder_text_color="#a8a8a8",
            text_color="black", fg_color="#ffffff", show="*", width=300, height=45
        )
        self.password_entry.grid(row=5, column=0, pady=0, sticky="w")
        

        ctk.CTkButton(rightFrame, command=self.handle_register,
                                text="Register", hover_color="#003a92", width=300, height=45,
                                fg_color="#4c40f7", cursor="hand2").grid(row=6, column=0, pady=(45, 0))

        tk.Label(rightFrame, text="Already have an account?", bg="#ffffff",
                fg="#718096", font=("Arial", 9), anchor="c").grid(row=8, column=0, pady=(40, 0))

        signuplabel = tk.Label(rightFrame, text="Login", bg="#ffffff",
                            fg="#4c40f7", font=("Arial", 9, "bold"), cursor="hand2")
        signuplabel.grid(row=8, column=0, padx=(0, 43), pady=(40, 0), sticky="e")

        #Hover underline
        signuplabel.bind("<Enter>", lambda e: signuplabel.config(font=("Arial", 9, "bold", "underline")))
        signuplabel.bind("<Leave>", lambda e: signuplabel.config(font=("Arial", 9, "bold")))

        signuplabel.bind("<Button-1>", self.switch_to_login)

        self.username_entry.bind("<Return>", self.handle_register)
        self.password_entry.bind("<Return>", self.handle_register)
        backFrame.bind_all("<Escape>", self.switch_to_login)

        self.current_frame = backFrame  
        
    def show_login(self):
        self.clear_frame()
        backFrame = tk.Frame(self, bg="#ffffff", width=700, height=500, borderwidth=1, relief="raised")
        backFrame.place(relx=0.5, rely=0.5, anchor="center")
        backFrame.pack_propagate(False)
        
        
        leftFrame = tk.Frame(backFrame, bg="#333333", padx=57, pady=0) #, borderwidth=1, relief="solid"
        leftFrame.place(relx=0.0, rely=0.5, relheight=1.0, anchor="w") # relwidth=0.8
        
        tk.Label(leftFrame, text="mag-design ta", bg="#ffffff",
                 font=("Arial", 22, "bold"), fg="#2d3748").grid(row=0, column=0)
        
        rightFrame = tk.Frame(backFrame, bg="#ffffff", padx=40, pady=0) #, borderwidth=1, relief="solid"
        rightFrame.place(relx=1.0, rely=0.5, relheight=1.0, anchor="e") # relwidth=0.8

        tk.Label(rightFrame, text="Welcome!", bg="#ffffff",
                 font=("Arial", 22, "bold"), fg="#2d3748").grid(row=0, column=0, pady=(40, 0))
        tk.Label(rightFrame, text="Sign in to continue", bg="#ffffff",
                 font=("Arial", 10), fg="#718096").grid(row=1, column=0, pady=0)
        
        #username
        tk.Label(rightFrame, text="Username", bg="#ffffff",
                 font=("Arial", 10), fg="#4a5568", anchor="w").grid(row=2, column=0, pady=(20, 0), sticky="w")
        self.username_entry = ctk.CTkEntry(
            rightFrame, border_width=1, border_color="#e6e6e6", font=("Arial", 13),
            placeholder_text="Enter Username", placeholder_text_color="#a8a8a8",
            text_color="black", fg_color="#ffffff", width=300, height=45
        )
        self.username_entry.grid(row=3, column=0, pady=0, sticky="w")

        #password
        tk.Label(rightFrame, text="Password", bg="#ffffff",
                 font=("Arial", 10), fg="#4a5568", anchor="w").grid(row=4, column=0, pady=(20, 0), sticky="w")
        self.password_entry = ctk.CTkEntry(
            rightFrame, border_width=1, border_color="#e6e6e6", font=("Arial", 13),
            placeholder_text="Enter Password", placeholder_text_color="#a8a8a8",
            text_color="black", fg_color="#ffffff", show="*", width=300, height=45
        )
        self.password_entry.grid(row=5, column=0, pady=0, sticky="w")

        #forgot password
        forgot_label = tk.Label(rightFrame, text="Forgot Password?", bg="#ffffff",
                                fg="#4c40f7", font=("Arial", 9, "bold"), cursor="hand2")
        forgot_label.grid(row=6, column=0, pady=(25, 0), sticky="e")

        #hover underline
        forgot_label.bind("<Enter>", lambda e: forgot_label.config(font=("Arial", 9, "bold", "underline")))
        forgot_label.bind("<Leave>", lambda e: forgot_label.config(font=("Arial", 9, "bold")))

        forgot_label.bind("<Button-1>", lambda e: self.show_forgot_password())  

        #login button
        ctk.CTkButton(rightFrame, command=self.handle_login,
                                text="Login", hover_color="#003a92", width=300, height=45,
                                fg_color="#4c40f7", cursor="hand2").grid(row=7, column=0, pady=(10, 0))


        #register link
        tk.Label(rightFrame, text="Don't have an account?", bg="#ffffff",
                fg="#718096", font=("Arial", 9), anchor="c").grid(row=8, column=0, pady=(40, 0))

        signuplabel = tk.Label(rightFrame, text="Sign up", bg="#ffffff",
                            fg="#4c40f7", font=("Arial", 9, "bold"), cursor="hand2")
        signuplabel.grid(row=8, column=0, padx=(0, 38), pady=(40, 0), sticky="e")

        #hover underline
        signuplabel.bind("<Enter>", lambda e: signuplabel.config(font=("Arial", 9, "bold", "underline")))
        signuplabel.bind("<Leave>", lambda e: signuplabel.config(font=("Arial", 9, "bold")))

        signuplabel.bind("<Button-1>", self.switch_to_register)

        self.username_entry.bind("<Return>", self.handle_login)
        self.password_entry.bind("<Return>", self.handle_login)

        self.current_frame = backFrame

    def show_forgot_password(self):
        self.clear_frame()
        backFrame = tk.Frame(self, bg="#ffffff", width=700, height=500, borderwidth=1, relief="raised")
        backFrame.place(relx=0.5, rely=0.5, anchor="center")
        backFrame.pack_propagate(False)
        
        
        leftFrame = tk.Frame(backFrame, bg="#333333", padx=57, pady=0) #, borderwidth=1, relief="solid"
        leftFrame.place(relx=0.0, rely=0.5, relheight=1.0, anchor="w") # relwidth=0.8
        
        tk.Label(leftFrame, text="mag-design ta", bg="#ffffff",
                 font=("Arial", 22, "bold"), fg="#2d3748").grid(row=0, column=0)
        
        rightFrame = tk.Frame(backFrame, bg="#ffffff", padx=40, pady=0) #, borderwidth=1, relief="solid"
        rightFrame.place(relx=1.0, rely=0.5, relheight=1.0, anchor="e") # relwidth=0.8

        tk.Label(rightFrame, text="Forgot Password", bg="#ffffff",
                font=("Arial", 22, "bold"), fg="#2d3748").grid(row=1, column=0, pady=(40, 0))
        tk.Label(rightFrame, text="Reset your password below", bg="#ffffff",
                font=("Arial", 10), fg="#718096").grid(row=2, column=0, pady=(0, 0))

        #username
        tk.Label(rightFrame, text="Username", bg="#ffffff",
                font=("Arial", 10), fg="#4a5568", anchor="w").grid(row=3, column=0, pady=(20, 0), sticky="w")
        self.forgot_username_entry = ctk.CTkEntry(
            rightFrame, border_width=1, border_color="#e6e6e6", font=("Arial", 13),
            placeholder_text="Enter Username", placeholder_text_color="#a8a8a8",
            text_color="black", fg_color="#ffffff", width=300, height=45
        )
        self.forgot_username_entry.grid(row=4, column=0, pady=(0, 0), sticky="w")

        #new password
        tk.Label(rightFrame, text="New Password", bg="#ffffff",
                font=("Arial", 10), fg="#4a5568", anchor="w").grid(row=5, column=0, pady=(20, 0), sticky="w")
        self.new_password_entry = ctk.CTkEntry(
            rightFrame, border_width=1, border_color="#e6e6e6", font=("Arial", 13),
            placeholder_text="New Password", placeholder_text_color="#a8a8a8",
            text_color="black", fg_color="#ffffff", show="*", width=300, height=45
        )
        self.new_password_entry.grid(row=6, column=0, pady=(0, 0), sticky="w")

        #confirm password
        tk.Label(rightFrame, text="Confirm Password", bg="#ffffff",
                font=("Arial", 10), fg="#4a5568", anchor="w").grid(row=7, column=0, pady=(20, 0), sticky="w")
        self.confirm_password_entry = ctk.CTkEntry(
            rightFrame, border_width=1, border_color="#e6e6e6", font=("Arial", 13),
            placeholder_text="Confirm Password", placeholder_text_color="#a8a8a8",
            text_color="black", fg_color="#ffffff", show="*", width=300, height=45
        )
        self.confirm_password_entry.grid(row=8, column=0, pady=(0, 0), sticky="w")

        #change button
        ctk.CTkButton(rightFrame, text="Change Password",
                                fg_color="#4c40f7", hover_color="#003a92", width=300, height=45,
                                command=self.handle_forgot_password).grid(row=9, column=0, pady=(30, 0))

        #back to login
        back_to_login = tk.Label(rightFrame, text="Back to Login", bg="#ffffff",
                                fg="#4c40f7", font=("Arial", 9, "bold"), cursor="hand2")
        back_to_login.grid(row=10, column=0, pady=(10, 0))
        back_to_login.bind("<Button-1>", self.switch_to_login)

        self.confirm_password_entry.bind("<Return>", self.handle_forgot_password)
        backFrame.bind_all("<Escape>", self.switch_to_login)

        self.current_frame = backFrame


        
        
        
        
        
        
        
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------  
    
    
    
    
    
    
    
    def bar_topFrame(self):
        self.clear_frame()
        self.bar_leftFrame()

        # Topbar (spans across both columns)
        topbarFrame = tk.Frame(self.backFrame, bg="#ffffff", borderwidth=1, relief="raised", height=60)
        topbarFrame.pack(fill="x", side="top")
        topbarFrame.pack_propagate(False)
        

        self.current_frame = self.backFrame   
         
    def bar_leftFrame(self):
        self.clear_frame()
        
        self.backFrame = tk.Frame(self, bg="#F0FFF0", borderwidth=1, relief="raised")
        self.backFrame.pack(fill="both", expand=True)
        sidecolor = "#ffffff"
        
        # Sidebar (left side)
        sidebarFrame = tk.Frame(self.backFrame, bg=sidecolor, borderwidth=1, relief="raised", width=200)
        sidebarFrame.pack(fill="y", side="left")
        sidebarFrame.pack_propagate(False)
        
        design = ctk.CTkButton(sidebarFrame, text="design/logo", text_color="black", hover_color=sidecolor, width=150, height=40, 
            fg_color=sidecolor, cursor="hand2", anchor="w", font=("Ubuntu", 20))
        design.grid(row=0, column=0, padx=(0, 0), pady=(20, 5))
            
        button_names = [
            ("Dashboard", self.show_dashboard),
            ("Personal Information", self.show_personal_info),
            ("Create Schedule", self.show_create_sched),
            ("Schedule", self.show_schedule),
            ("To Do", self.show_to_do) ,
            ("Calendar", self.show_calendar),
        ]
        icons = [
            "assets/images/sidebar_icons/home1.png",
            "assets/images/sidebar_icons/personal_info2.png",
            "assets/images/sidebar_icons/create1.png",
            "assets/images/sidebar_icons/schedule2.png",
            "assets/images/sidebar_icons/to-do-list1.png",
            "assets/images/sidebar_icons/calendar1.png",
        ]
        index = 0
        for btn_name in button_names:
            name, cmd = btn_name
            icn = Image.open(icons[index]).resize((20, 20))
            picture = ImageTk.PhotoImage(icn)
            pic1 = tk.Label(sidebarFrame, image=picture, bg="#ffffff")
            pic1.image = picture  
            pic1.grid(row=index + 1, column=0, padx=(30, 0), sticky="w")
            

            btn = ctk.CTkButton(sidebarFrame, text=name, text_color="black", hover_color=sidecolor, width=155, height=40, 
                fg_color=sidecolor, cursor="hand2", anchor="w", command=cmd)
            btn.grid(row=index + 1, column=0, padx=(60, 0), pady=5)


            btn.bind("<Enter>", lambda e, b=btn: b.configure(text_color="blue"))
            btn.bind("<Leave>", lambda e, b=btn: b.configure(text_color="black"))
        
            index += 1
        
        ctk.CTkButton(sidebarFrame, text="logout",
            fg_color="#4c40f7", hover_color="#003a92", width=100, height=30,
            command=self.show_login).pack(padx=20, pady=20, side="bottom")
        
                # Main content (right side, below topbar)

        self.current_frame = self.backFrame    
        
    def show_dashboard(self):
        self.clear_frame()
        self.bar_topFrame()
        mainFrame = tk.Frame(self.backFrame, bg="#e0e0e0", borderwidth=1, relief="raised", height=60)
        mainFrame.pack(fill="both", side="right", expand=True)
        
        widgetFrame = tk.Frame(mainFrame, bg="#ffffff")
        widgetFrame.pack(expand=True)

        
        
        tk.Label(widgetFrame, text="Dashboard", font=("Calibri", 20)).pack(fill="x", expand=True)
        
        
        
        self.current_frame = self.backFrame
        
        
    def show_personal_info(self):
        self.clear_frame()
        self.bar_topFrame()
        mainFrame = tk.Frame(self.backFrame, bg="#e0e0e0", borderwidth=1, relief="raised", height=60)
        mainFrame.pack(fill="both", side="right", expand=True)
        
        widgetFrame = tk.Frame(mainFrame, bg="#ffffff")
        widgetFrame.pack(expand=True)
        
        
        tk.Label(widgetFrame, text="Personal Information", font=("Calibri", 20)).pack(fill="x", expand=True)
        
                
        self.current_frame = self.backFrame
        
    def show_create_sched(self):
        self.clear_frame()
        self.bar_topFrame()
        mainFrame = tk.Frame(self.backFrame, bg="#e0e0e0", borderwidth=1, relief="raised", height=60)
        mainFrame.pack(fill="both", side="right", expand=True)

        widgetFrame = tk.Frame(mainFrame, bg="#ffffff")
        widgetFrame.pack(expand=True)
        
        
        tk.Label(widgetFrame, text="Create Schedule", font=("Calibri", 20)).pack(fill="x", expand=True)
             
        
        self.current_frame = self.backFrame
        
    def show_schedule(self):
        self.clear_frame()
        self.bar_topFrame()
        mainFrame = tk.Frame(self.backFrame, bg="#e0e0e0", borderwidth=1, relief="raised", height=60)
        mainFrame.pack(fill="both", side="right", expand=True)
        
        
        bg_color = "#ffffff"
        widgetFrame = tk.Frame(mainFrame, bg=bg_color)
        widgetFrame.pack(side="top")
        top_label = [
            "Time", "Monday" ,"Tuesday" ,"Wednesday" ,"Thursday" ,"Friday" ,"Saturday" ,"Sunday",  
        ]
        time = [
            "7:30 AM - 8:00 AM", "8:00 AM - 8:30 AM", "8:30 AM - 9:00 AM", "9:00 AM - 9:30 AM", "9:30 AM - 10:00 AM", 
            "10:00 AM - 10:30 AM", "10:30 AM - 11:00 AM", "11:00 AM - 11:30 AM", "11:30 AM - 12:00 PM", "12:00 PM - 12:30 PM", 
            "12:30 PM - 1:00 PM", "1:00 PM - 1:30 PM", "1:30 PM - 2:00 PM", "2:00 PM - 2:30 PM", "2:30 PM - 3:00 PM", 
            "3:00 PM - 3:30 PM", "3:30 PM - 4:00 PM", "4:00 PM - 4:30 PM", "4:30 PM - 5:00 PM", "5:00 PM - 5:30 PM", 
            "5:30 PM - 6:00 PM", "6:00 PM - 6:30 PM", "6:30 PM - 7:00 PM", "7:00 PM - 7:30 PM"
        ]
        
        for i in range(len(top_label)):
            ctk.CTkLabel(widgetFrame, text=top_label[i], font=("Calibri", 15, "bold"), fg_color=bg_color, text_color="black"
                ).grid(row=0, column=i, padx=30, pady=10)
            
            
        for i in range(len(time)):
            ctk.CTkLabel(widgetFrame, text=time[i], font=("Calibri", 15, "bold"), fg_color=bg_color, text_color="black"
                ).grid(row=i + 1, column=0, padx=10, pady=10)
            

        ctk.CTkLabel(widgetFrame, text="Wala pa nahuman", font=("Calibri", 50, "bold"), fg_color=bg_color, text_color="black"
            ).grid(row=1, column=1, padx=10, pady=10)
            
        # for i in range(len()):
        #     tk.Label(widgetFrame, text=top_label[i], font=("Calibri", 12), bg=bg_color).grid(row=0, column=i, padx=30)
            
            
            
            
        
               
        self.current_frame = self.backFrame
        
        
    def show_to_do(self):
        self.clear_frame()
        self.bar_topFrame()
        mainFrame = tk.Frame(self.backFrame, bg="#e0e0e0", borderwidth=1, relief="raised", height=60)
        mainFrame.pack(fill="both", side="right", expand=True)
        
        widgetFrame = tk.Frame(mainFrame, bg="#ffffff")
        widgetFrame.pack(expand=True)
        
        
        tk.Label(widgetFrame, text="To Do", font=("Calibri", 20)).pack(fill="x", expand=True)
        
        
        self.current_frame = self.backFrame
        
    def show_calendar(self):
        self.clear_frame()
        self.bar_topFrame()
        mainFrame = tk.Frame(self.backFrame, bg="#e0e0e0", borderwidth=1, relief="raised", height=60)
        mainFrame.pack(fill="both", side="right", expand=True)
        
        widgetFrame = tk.Frame(mainFrame, bg="#ffffff")
        widgetFrame.pack(expand=True)
        
        
        tk.Label(widgetFrame, text="Calendar", font=("Calibri", 20)).pack(fill="x", expand=True)
        
        
        self.current_frame = self.backFrame    
        
        
        
        
        
        
        
        
        
        
        
        