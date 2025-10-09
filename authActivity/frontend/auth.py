#standard library
import tkinter as tk

#third-party
import customtkinter as ctk
from PIL import Image
from utils.resource_path import resource_path

#local imports
from authActivity.backend.UserAccount import UserAccount

class Auth(tk.Frame):
    def __init__(self, master, user_account, on_login_success):
        super().__init__(master, bg="#f5f5f5")
        self.user = user_account
        self.on_login_success = on_login_success
        
        self.pack(fill="both", expand=True)

        self.notif_label = ctk.CTkLabel(self,text="",fg_color='transparent',
                    text_color="#000000",font=("Arial", 11),padx=20,pady=12,corner_radius=5)
        self.notif_label.place(relx=1.0, rely=-0.0, anchor="ne", y=10, x=-10)

        self.current_frame = None
    
        # if self.on_login_success:
        #     self.after(100, self.on_login_success)  # schedule callback after Tk loop starts
        #     self.pack_forget()
        #     return
        self.show_register()
              
# initializing ↑ ↑ ↑ ↑ ↑  - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
        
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
            self.pack_forget()
            if self.on_login_success:   # fire callback
                self.on_login_success()

    def forgot_password(self, username, new_password, confirm_password):
        if username not in self.accounts:
            return "Username not found."
        if not new_password or not confirm_password:
            return "Please fill in all fields."
        if new_password != confirm_password:
            return "Passwords do not match."
        if len(new_password) < 6:
            return "Password must be at least 6 characters."
        self.accounts[username]["password"] = new_password
        self.save_accounts()  # If you have a method to persist changes
        return "Password successfully updated!"        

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
            self.forgot_username_entry.delete(0, "end")
            self.new_password_entry.delete(0, "end")
            self.confirm_password_entry.delete(0, "end")
            self.switch_to_login()
            
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
    
    def show_register(self):
        self.clear_frame()
        
        backFrame = tk.Frame(self, bg="#ffffff", width=700, height=500, borderwidth=1, relief="raised")
        backFrame.place(relx=0.5, rely=0.5, anchor="center")
        backFrame.pack_propagate(False)
        
        
        leftFrame = tk.Frame(backFrame, bg="#333333", padx=57, pady=0) #, borderwidth=1, relief="solid"
        leftFrame.place(relx=0.0, rely=0.5, relheight=1.0, anchor="w") # relwidth=0.8
        
        tk.Label(leftFrame, text="Novem Clyde Daniel", bg="#ffffff",
                 font=("Arial", 10, "bold"), fg="#2d3748").grid(row=5, column=2)
        
        rightFrame = tk.Frame(backFrame, bg="#ffffff", padx=40, pady=0) #, borderwidth=1, relief="solid"
        rightFrame.place(relx=1.0, rely=0.5, relheight=1.0, anchor="e") # relwidth=0.8

        tk.Label(rightFrame, text="Create Account", bg="#ffffff",
                 font=("Ubuntu", 22, "bold"), fg="#2d3748").grid(row=0, column=0, pady=(40, 0))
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
        
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
      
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
                 font=("Ubuntu", 22, "bold"), fg="#2d3748").grid(row=0, column=0, pady=(40, 0))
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
        
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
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
        
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 