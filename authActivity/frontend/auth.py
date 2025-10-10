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

        self._left_bg_original = None

        self.current_frame = None
    
        # if self.on_login_success:
        #     self.after(100, self.on_login_success)  # schedule callback after Tk loop starts
        #     self.pack_forget()
        #     return
        self.show_login()
              
# initializing ↑ ↑ ↑ ↑ ↑  - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
        
    def show_notif(self, message):
        if message:
            self.notif_label.configure(text=message, fg_color="#ffffff")  
            self.notif_label.lift()
            self.after(5000, self.clear_notif)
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
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        message = self.user.login(username, password)
        self.show_notif(message)

        if message == "Login successful":
            self.username_entry.delete(0, "end")
            self.password_entry.delete(0, "end")
            self.pack_forget()
            if self.on_login_success:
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
        self.save_accounts()
        return "Password successfully updated!"        

    def handle_register(self, event=None):
        username = self.username_entry.get()
        password = self.password_entry.get()
        message = self.user.register(username, password)
        self.show_notif(message)

        if message == "Registration successful":
            self.username_entry.delete(0, "end")
            self.password_entry.delete(0, "end")
            self.username_entry.focus_set() 
    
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

#Toggle password visibility for Register/Login password fields.
    def toggle_password_visibility(self, entry, btn):

        if entry.cget("show") == "":
            entry.configure(show="●")
            btn.configure(text="⌣")
        else:
            entry.configure(show="")
            btn.configure(text="👁")

    
    # - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
    
    def show_register(self):
        self.clear_frame()

    # === MAIN CONTAINER ===
        backFrame = ctk.CTkFrame(self,
        fg_color="#ECF4FF",
        width=10,
        height=520,
        corner_radius=20,
        )
        backFrame.place(relx=0.97, rely=0.60)
        backFrame.pack(expand=True, fill="both")
        backFrame.pack_propagate(False)

    # === LEFT PANEL ===
        leftFrame = ctk.CTkFrame(
        backFrame,
        fg_color="#ECF4FF",
        corner_radius=0,
        )
        leftFrame.place(relx=0.0, rely=0.5, relheight=1.0, relwidth=0.999, anchor="w")

    # Load and show background image
        original_img = Image.open(resource_path("assets/images/bg1.png"))
        bg_image = ctk.CTkImage(light_image=original_img, size=(1500, 900))
        bg_label = ctk.CTkLabel(leftFrame, text="", image=bg_image)
        bg_label.place(relx=0.5, rely=0.5, anchor="center")

    # Automatically resize image when window changes
        def resize_bg(event):
            new_w, new_h = event.width, event.height
            resized = original_img.resize((new_w, new_h))
            new_ctk_img = ctk.CTkImage(light_image=resized, size=(new_w, new_h))
            bg_label.configure(image=new_ctk_img)
            bg_label.image = new_ctk_img  # prevent garbage collection

            leftFrame.bind("<Configure>", resize_bg)

    # === RIGHT PANEL ===

        rightFrame = ctk.CTkFrame(
        backFrame,
        fg_color="#ffffff",
        border_width=2,
        border_color="#9D9D9D",
        corner_radius=45,
        )
        rightFrame.place(relx=0.71, rely=0.60, relheight=1.0, relwidth=0.40, anchor="e")

    # === TITLE ===
        tk.Label(
        rightFrame,
        text="Create Account",
        bg="#ffffff",
        font=("Ubuntu", 30, "bold"),
        fg="#2d3748",
        ).place(relx=0.25, rely=0.15)

        tk.Label(
        rightFrame,
        text="Sign up to continue",
        bg="#ffffff",
        font=("Arial", 15),
        fg="#718096",
        ).place(relx=0.36, rely=0.22)

        self.notif_label = ctk.CTkLabel(
        self,text="",
        fg_color='transparent',
        text_color="red",
        font=("Arial", 12, "bold"),
        )
        self.notif_label.place(relx=0.516, rely=0.380, anchor="center", y=10, x=-10)

    # === USERNAME ENTRY ===
        tk.Label(
        rightFrame,
        text="Username",
        bg="#ffffff",
        font=("Arial", 14, "bold"),
        fg="#4a5568",
         ).place(relx=0.27, rely=0.31)

        self.username_entry = ctk.CTkEntry(
        rightFrame,
        border_width=2,
        border_color="#d1d1d1",
        font=("Arial", 14),
        placeholder_text="Enter Username",
        placeholder_text_color="#a8a8a8",
        text_color="black",
        fg_color="#ffffff",
        width=313,
        height=45,
        corner_radius=30,
        )
        self.username_entry.place(relx=0.24, rely=0.35)

    # === PASSWORD ENTRY ===
        tk.Label(
        rightFrame, text="Password", bg="#ffffff",
        font=("Arial", 14, "bold"), fg="#4a5568",
        ).place(relx=0.27, rely=0.44)

        self.password_entry = ctk.CTkEntry(
        rightFrame,
        border_width=2,
        border_color="#d1d1d1",
        font=("Arial", 13),
        placeholder_text="Enter Password",
        placeholder_text_color="#a8a8a8",
        text_color="black",
        fg_color="#ffffff",
        show="●", width=260,
        height=45,
        corner_radius=30,
        )
        self.password_entry.place(relx=0.24, rely=0.48)

    #Show/Hide toggle
        self.toggle_btn_reg = ctk.CTkButton(
        rightFrame,
        text="⌣",
        width=40,
        height=40,
        fg_color="#ffffff",
        text_color="#4a5568",
        font=("Arial", 16, "bold"),
        hover_color="#f0f0f0",
        corner_radius=20,
        command=lambda: self.toggle_password_visibility(self.password_entry, self.toggle_btn_reg)
        )
        self.toggle_btn_reg.place(relx=0.80, rely=0.48)

    # === REGISTER BUTTON ===
        ctk.CTkButton(
        rightFrame,
        command=self.handle_register,
        text="Register",
        text_color="white",
        font=("Arial", 15),
        hover_color="#00145d",
        width=170,
        height=45,
        fg_color="#354eab",
        cursor="hand2",
        corner_radius=35,
        ).place(relx=0.36, rely=0.58)

    # === SIGN IN LINK ===
        tk.Label(
        rightFrame,
        text="Already have an account?",
        bg="#ffffff",
        fg="#718096",
        font=("Arial", 10),
        ).place(relx=0.32, rely=0.70)

        signuplabel = tk.Label(
        rightFrame,
        text="Login",
        bg="#ffffff",
        fg="#354eab",
        font=("Arial", 10, "bold"),
        cursor="hand2",
        )
        signuplabel.place(relx=0.58, rely=0.70)
        signuplabel.bind("<Enter>", lambda e: signuplabel.config(font=("Arial", 10, "bold", "underline")))
        signuplabel.bind("<Leave>", lambda e: signuplabel.config(font=("Arial", 10, "bold")))
        signuplabel.bind("<Button-1>", self.switch_to_login)

    # === KEY BINDINGS ===
        self.username_entry.bind("<Return>", self.handle_register)
        self.password_entry.bind("<Return>", self.handle_register)

        self.master.bind("<Escape>", lambda e: self.switch_to_login())

        self.current_frame = backFrame


# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
    def show_login(self):
        self.clear_frame()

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
        bg_label.place(relx=0.5, rely=0.5, anchor="center")

    # === RIGHT PANEL ===

        rightFrame = ctk.CTkFrame(
        backFrame,
        fg_color="#ffffff",
        border_width=2,
        border_color="#9D9D9D",
        corner_radius=45,
        )
        rightFrame.place(relx=0.97, rely=0.60, relheight=1.0, relwidth=0.33, anchor="e")

    # === TITLE ===
        tk.Label(
        rightFrame,
        text="Welcome!",
        bg="#ffffff",
        font=("Ubuntu", 30, "bold"),
        fg="#2d3748",
        ).place(relx=0.30, rely=0.12)

        tk.Label(
        rightFrame,
        text="Sign in to continue",
        bg="#ffffff",
        font=("Arial", 15),
        fg="#718096",
        ).place(relx=0.33, rely=0.19)

        self.notif_label = ctk.CTkLabel(
        self,text="",
        fg_color='transparent',
        text_color="red",
        font=("Arial", 15, "bold"),
        )
        self.notif_label.place(relx=0.450, rely=0.373, anchor="e", y=10, x=600)
        
        # === USERNAME ENTRY ===
        tk.Label(
        rightFrame,
        text="Username",
        bg="#ffffff",
        font=("Arial", 14, "bold"),
        fg="#4a5568",
         ).place(relx=0.19, rely=0.31)

        self.username_entry = ctk.CTkEntry(
        rightFrame,
        border_width=2,
        border_color="#d1d1d1",
        font=("Arial", 14),
        placeholder_text="Enter Username",
        placeholder_text_color="#a8a8a8",
        text_color="black",
        fg_color="#ffffff",
        width=313,
        height=45,
        corner_radius=30,
        )
        self.username_entry.place(relx=0.18, rely=0.35)

        # === PASSWORD ENTRY ===
        tk.Label(
        rightFrame,
        text="Password",
        bg="#ffffff",
        font=("Arial", 14, "bold"),
        fg="#4a5568",
        ).place(relx=0.19, rely=0.44)

        self.password_entry = ctk.CTkEntry(
        rightFrame,
        border_width=2,
        border_color="#d1d1d1",
        font=("Arial", 13),
        placeholder_text="Enter Password",
        placeholder_text_color="#a8a8a8",
        text_color="black",
        fg_color="#ffffff",
        show="●",
        width=255,
        height=45,
        corner_radius=30,
        )
        self.password_entry.place(relx=0.18, rely=0.48)

        self.toggle_btn_log = ctk.CTkButton(
        rightFrame,
        text="⌣",
        width=10,
        height=40,
        fg_color="#ffffff",
        text_color="#4a5568",
        font=("Arial", 16),
        hover_color="#f0f0f0",
        corner_radius=40,
        command=lambda: self.toggle_password_visibility(self.password_entry, self.toggle_btn_log)
        )
        self.toggle_btn_log.place(relx=0.70, rely=0.48)

    # === Forgot Password ===
        forgot_label = tk.Label(
        rightFrame,
        text="Forgot Password?",
        bg="#ffffff",
        fg="#354eab",
        font=("Arial", 9, "bold"),
        cursor="hand2")
        forgot_label.place(relx=0.555, rely=0.537)

        forgot_label.bind("<Enter>", lambda e: forgot_label.config(font=("Arial", 9, "bold", "underline")))
        forgot_label.bind("<Leave>", lambda e: forgot_label.config(font=("Arial", 9, "bold")))

        forgot_label.bind("<Button-1>", lambda e: self.show_forgot_password())  

    # === REGISTER BUTTON ===
        ctk.CTkButton(
        rightFrame,
        command=self.handle_login,
        text="Login",
        text_color="white",
        font=("Arial", 15),
        hover_color="#00145d",
        width=170,
        height=45,
        fg_color="#354eab",
        cursor="hand2",
        corner_radius=35,
        ).place(relx=0.33, rely=0.58)

        tk.Label(
        rightFrame,
        text="Don't have an account?",
        bg="#ffffff",
        fg="#718096",
        font=("Arial", 10),
        ).place(relx=0.30, rely=0.70)

        signuplabel = tk.Label(
        rightFrame,
        text="Sign Up",
        bg="#ffffff",
        fg="#354eab",
        font=("Arial", 9, "bold"),
        cursor="hand2")
        signuplabel.place(relx=0.58, rely=0.70)

        signuplabel.bind("<Enter>", lambda e: signuplabel.config(font=("Arial", 9, "bold", "underline")))
        signuplabel.bind("<Leave>", lambda e: signuplabel.config(font=("Arial", 9, "bold")))

        signuplabel.bind("<Button-1>", self.switch_to_register)

        self.username_entry.bind("<Return>", self.handle_login)
        self.password_entry.bind("<Return>", self.handle_login)

        self.master.bind("<Escape>", lambda e: self.switch_to_register())

        self.current_frame = backFrame

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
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
 