import tkinter as tk
import customtkinter
from PIL import ImageTk, Image
from customtkinter import CTkImage
from authActivity.backend.UserAccount import UserAccount

class Auth(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bg="#f5f5f5")
        self.user = UserAccount()
        self.pack(fill="both", expand=True)

        self.notif_label = customtkinter.CTkLabel(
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

        self.show_register()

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
       
        
    def show_login(self):
        self.clear_frame()
        mainFrame = tk.Frame(self, bg="#ffffff", width=420, padx=40, pady=0, height=480)
        mainFrame.place(relx=0.5, rely=0.5, anchor="center")
        mainFrame.pack_propagate(False)

        tk.Label(mainFrame, text="Welcome!", bg="#ffffff",
                 font=("Arial", 22, "bold"), fg="#2d3748").pack(pady=(35,2))
        tk.Label(mainFrame, text="Sign in to continue", bg="#ffffff",
                 font=("Arial", 10), fg="#718096").pack(pady=(0,20))

        #username
        tk.Label(mainFrame, text="Username", bg="#ffffff",
                 font=("Arial", 10), fg="#4a5568", anchor="w").pack(fill="x")
        self.username_entry = customtkinter.CTkEntry(
            mainFrame, border_width=1, border_color="#e6e6e6", font=("Arial", 13),
            placeholder_text="Enter Username", placeholder_text_color="#a8a8a8",
            text_color="black", fg_color="#ffffff"
        )
        self.username_entry.pack(fill="x", pady=(0,15), ipady=8)

        #password
        tk.Label(mainFrame, text="Password", bg="#ffffff",
                 font=("Arial", 10), fg="#4a5568", anchor="w").pack(fill="x")
        self.password_entry = customtkinter.CTkEntry(
            mainFrame, border_width=1, border_color="#e6e6e6", font=("Arial", 13),
            placeholder_text="Enter Password", placeholder_text_color="#a8a8a8",
            text_color="black", fg_color="#ffffff", show="*"
        )
        self.password_entry.pack(fill="x", pady=(4,20), ipady=8)

                #forgot password
        forgot_label = tk.Label(mainFrame, text="Forgot Password?", bg="#ffffff",
                                fg="#4c40f7", font=("Arial", 9, "bold"), cursor="hand2")
        forgot_label.pack(anchor="e", pady=(0, 10))

        #hover underline
        forgot_label.bind("<Enter>", lambda e: forgot_label.config(font=("Arial", 9, "bold", "underline")))
        forgot_label.bind("<Leave>", lambda e: forgot_label.config(font=("Arial", 9, "bold")))

        forgot_label.bind("<Button-1>", lambda e: self.show_forgot_password())  

        #login button
        customtkinter.CTkButton(mainFrame, command=self.handle_login,
                                text="Login", hover_color="#003a92",
                                fg_color="#4c40f7", cursor="hand2").pack(fill="x", pady=(0,15), ipady=8)


        #register link
        tk.Label(mainFrame, text="Don't have an account?", bg="#ffffff",
                fg="#718096", font=("Arial", 9), anchor="c").pack(side="left", padx=(74,0))

        signuplabel = tk.Label(mainFrame, text="Sign up", bg="#ffffff",
                            fg="#4c40f7", font=("Arial", 9, "bold"), cursor="hand2")
        signuplabel.pack(side="left")

        #hover underline
        signuplabel.bind("<Enter>", lambda e: signuplabel.config(font=("Arial", 9, "bold", "underline")))
        signuplabel.bind("<Leave>", lambda e: signuplabel.config(font=("Arial", 9, "bold")))

        signuplabel.bind("<Button-1>", self.switch_to_register)

        self.username_entry.bind("<Return>", self.handle_login)
        self.password_entry.bind("<Return>", self.handle_login)

        self.current_frame = mainFrame

    def show_forgot_password(self):
        self.clear_frame()
        mainFrame = tk.Frame(self, bg="#ffffff", width=420, padx=40, pady=30, height=480)
        mainFrame.place(relx=0.5, rely=0.5, anchor="center")
        mainFrame.pack_propagate(False)

        tk.Label(mainFrame, text="Forgot Password", bg="#ffffff",
                font=("Arial", 22, "bold"), fg="#2d3748").pack(pady=(0, 2))
        tk.Label(mainFrame, text="Reset your password below", bg="#ffffff",
                font=("Arial", 10), fg="#718096").pack(pady=(0, 20))

        #username
        tk.Label(mainFrame, text="Username", bg="#ffffff",
                font=("Arial", 10), fg="#4a5568", anchor="w").pack(fill="x")
        self.forgot_username_entry = customtkinter.CTkEntry(
            mainFrame, border_width=1, border_color="#e6e6e6", font=("Arial", 13),
            placeholder_text="Enter Username", placeholder_text_color="#a8a8a8",
            text_color="black", fg_color="#ffffff"
        )
        self.forgot_username_entry.pack(fill="x", pady=(0, 15), ipady=8)

        #new password
        tk.Label(mainFrame, text="New Password", bg="#ffffff",
                font=("Arial", 10), fg="#4a5568", anchor="w").pack(fill="x")
        self.new_password_entry = customtkinter.CTkEntry(
            mainFrame, border_width=1, border_color="#e6e6e6", font=("Arial", 13),
            placeholder_text="New Password", placeholder_text_color="#a8a8a8",
            text_color="black", fg_color="#ffffff", show="*"
        )
        self.new_password_entry.pack(fill="x", pady=(0, 15), ipady=8)

        #confirm password
        tk.Label(mainFrame, text="Confirm Password", bg="#ffffff",
                font=("Arial", 10), fg="#4a5568", anchor="w").pack(fill="x")
        self.confirm_password_entry = customtkinter.CTkEntry(
            mainFrame, border_width=1, border_color="#e6e6e6", font=("Arial", 13),
            placeholder_text="Confirm Password", placeholder_text_color="#a8a8a8",
            text_color="black", fg_color="#ffffff", show="*"
        )
        self.confirm_password_entry.pack(fill="x", pady=(0, 20), ipady=8)

        #change button
        customtkinter.CTkButton(mainFrame, text="Change Password",
                                fg_color="#4c40f7", hover_color="#003a92",
                                command=self.handle_forgot_password).pack(fill="x", pady=(0, 15), ipady=8)

        #back to login
        back_to_login = tk.Label(mainFrame, text="Back to Login", bg="#ffffff",
                                fg="#4c40f7", font=("Arial", 9, "bold"), cursor="hand2")
        back_to_login.pack()
        back_to_login.bind("<Button-1>", self.switch_to_login)

        self.confirm_password_entry.bind("<Return>", self.handle_forgot_password)
        mainFrame.bind_all("<Escape>", self.switch_to_login)

        self.current_frame = mainFrame

    def show_register(self):
        self.clear_frame()

        mainFrame = tk.Frame(self, bg="#ffffff", width=420, padx=40, pady=0, height=480)
        mainFrame.place(relx=0.5, rely=0.5, anchor="center")
        mainFrame.pack_propagate(False)

        tk.Label(mainFrame, text="Create Account", bg="#ffffff",
                 font=("Arial", 22, "bold"), fg="#2d3748").pack(pady=(34,2))
        tk.Label(mainFrame, text="Sign in to continue", bg="#ffffff",
                 font=("Arial", 10), fg="#718096").pack(pady=(0,20))

        tk.Label(mainFrame, text="Username", bg="#ffffff",
                 font=("Arial", 10), fg="#4a5568", anchor="w").pack(fill="x")
        self.username_entry = customtkinter.CTkEntry(
            mainFrame, border_width=1, border_color="#e6e6e6", font=("Arial", 13),
            placeholder_text="Enter Username", placeholder_text_color="#a8a8a8",
            text_color="black", fg_color="#ffffff"
        )
        self.username_entry.pack(fill="x", pady=(0,15), ipady=8)

        tk.Label(mainFrame, text="Password", bg="#ffffff",
                 font=("Arial", 10), fg="#4a5568", anchor="w").pack(fill="x")
        self.password_entry = customtkinter.CTkEntry(
            mainFrame, border_width=1, border_color="#e6e6e6", font=("Arial", 13),
            placeholder_text="Enter Password", placeholder_text_color="#a8a8a8",
            text_color="black", fg_color="#ffffff", show="*", 
        )
        self.password_entry.pack(fill="x", pady=(4,20), ipady=8)
        

        customtkinter.CTkButton(mainFrame, command=self.handle_register,
                                text="Register", hover_color="#003a92",
                                fg_color="#4c40f7", cursor="hand2").pack(fill="x", pady=(30,15), ipady=8)

        tk.Label(mainFrame, text="Already have an account?", bg="#ffffff",
                fg="#718096", font=("Arial", 9), anchor="c").pack(side="left", padx=(74,0))

        signuplabel = tk.Label(mainFrame, text="Login", bg="#ffffff",
                            fg="#4c40f7", font=("Arial", 9, "bold"), cursor="hand2")
        signuplabel.pack(side="left")

        #Hover underline
        signuplabel.bind("<Enter>", lambda e: signuplabel.config(font=("Arial", 9, "bold", "underline")))
        signuplabel.bind("<Leave>", lambda e: signuplabel.config(font=("Arial", 9, "bold")))

        signuplabel.bind("<Button-1>", self.switch_to_login)

        self.username_entry.bind("<Return>", self.handle_register)
        self.password_entry.bind("<Return>", self.handle_register)
        mainFrame.bind_all("<Escape>", self.switch_to_login)

        self.current_frame = mainFrame
        
    def show_dashboard(self):
        self.clear_frame()

        dashFrame = tk.Frame(self, bg="#ffffff", width=420, padx=40, pady=30, height=480)
        dashFrame.place(relx=0.5, rely=0.5, anchor="center")
        dashFrame.pack_propagate(False)

        customtkinter.CTkButton(dashFrame, text="Logout", fg_color="#4c40f7",
            hover_color="#003a92", command=self.show_login).grid(row=0,column=2, padx=(20, 50), pady=(20, 43), sticky="e", columnspan=6)

        pfp = Image.open("assets/images/profile-picture.png").resize((150, 150))
        photo1 = ImageTk.PhotoImage(pfp)
        profile = tk.Label(dashFrame, image=photo1, bg="#ffffff")
        profile.image = photo1  
        profile.grid(row=1,column=0, rowspan=3, padx=(50, 10))

        
        tk.Label(dashFrame, text=f"Hi, {self.user.current_user}!",
            bg="#ffffff", font=("Arial", 20, "bold"), fg="#2d3748").grid(row=1, column=1, sticky="w", padx=10)
        
        #count likes and posts
        user_posts = self.user.accounts[self.user.current_user]["post"]
        count_post = len(user_posts)
        count_likes = sum(post["likes"] for post in user_posts)
        
        tk.Label(dashFrame, text=f"{count_post}",
            bg="#ffffff", font=("Arial", 15), fg="#2d3748").grid(row=2, column=1, padx=(30,10), pady=(10, 0))
        
        tk.Label(dashFrame, text=f"{count_likes}",
            bg="#ffffff", font=("Arial", 15), fg="#2d3748").grid(row=2, column=2, padx=0, pady=(10, 0))

        tk.Label(dashFrame, text=f"posts",
            bg="#ffffff", font=("Arial", 15), fg="#2d3748").grid(row=3, column=1, padx=(30,10))
        tk.Label(dashFrame, text=f"likes",
            bg="#ffffff", font=("Arial", 15), fg="#2d3748").grid(row=3, column=2)

        customtkinter.CTkButton(dashFrame, text="Create a post", fg_color="#e6e6e6",
            hover_color="#CCCCCC", text_color="#000000", 
                command=self.show_create_post).grid(row=4, column=0, pady=(40,50), columnspan=3)
        
        customtkinter.CTkButton(dashFrame, text="View posts", fg_color="#f0f0f0",
            hover_color="#CCCCCC", text_color="#000000", 
                command=self.show_view_post).grid(row=4, column=1, pady=(40,50), columnspan=7)
        
        self.current_frame = dashFrame