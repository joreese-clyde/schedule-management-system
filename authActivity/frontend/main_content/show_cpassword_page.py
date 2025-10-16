import tkinter as tk
import customtkinter as ctk
from PIL import Image
from utils.resource_path import resource_path # Make sure this exists in your project

class ShowChangePasswordPage(ctk.CTkFrame):
    def __init__(self, master, backend):
        super().__init__(master, fg_color="#f0f0f0")
        self.current_frame = ShowChangePasswordPage
        self.backend = backend
        self.clear_frame() 


    def show_page(self, name):
        if name == "Change_Password":
            self.show_change_password()

    def clear_frame(self):
        for widget in self.winfo_children():
            if widget.winfo_exists():
                widget.destroy()
        self.current_frame = None

    def testing_function(self, name):
        print(name, "button is working!")


    def handle_change_password(self):
        """Opens the Change Password page inside the content area."""
        self.clear_frame()

        backFrame = ctk.CTkFrame(self.contentFrame, fg_color="#ECF4FF", corner_radius=20)
        backFrame.pack(fill="both", expand=True)
        backFrame.pack_propagate(False)

        tk.Label(
            backFrame,
            text="Change Password",
            bg="#ECF4FF",
            font=("Ubuntu", 28, "bold"),
            fg="#2d3748"
        ).pack(pady=(40, 5))

        tk.Label(
            backFrame,
            text="Update your account credentials below",
            bg="#ECF4FF",
            font=("Arial", 13),
            fg="#4a5568"
        ).pack(pady=(0, 20))

        # === USERNAME FIELD ===
        ctk.CTkLabel(backFrame, text="Username:", text_color="#000000").pack(pady=(10, 0))
        self.username_entry = ctk.CTkEntry(backFrame, placeholder_text="Enter Username", width=300)
        self.username_entry.pack(pady=(0, 10))

        # === CURRENT PASSWORD ===
        ctk.CTkLabel(backFrame, text="Current Password:", text_color="#000000").pack(pady=(10, 0))
        self.current_password_entry = ctk.CTkEntry(backFrame, placeholder_text="Enter Current Password", show="●", width=300)
        self.current_password_entry.pack(pady=(0, 10))

        # === NEW PASSWORD ===
        ctk.CTkLabel(backFrame, text="New Password:", text_color="#000000").pack(pady=(10, 0))
        self.new_password_entry = ctk.CTkEntry(backFrame, placeholder_text="Enter New Password", show="●", width=300)
        self.new_password_entry.pack(pady=(0, 10))

        # === CONFIRM NEW PASSWORD ===
        ctk.CTkLabel(backFrame, text="Confirm New Password:", text_color="#000000").pack(pady=(10, 0))
        self.confirm_password_entry = ctk.CTkEntry(backFrame, placeholder_text="Confirm New Password", show="●", width=300)
        self.confirm_password_entry.pack(pady=(0, 20))

        # === SUBMIT BUTTON ===
        ctk.CTkButton(
            backFrame,
            text="Update Password",
            fg_color="#354eab",
            hover_color="#00145d",
            text_color="white",
            width=200,
            command=self.update_password_action
        ).pack(pady=(10, 10))

        # === CANCEL / BACK BUTTON ===
        ctk.CTkButton(
            backFrame,
            text="Cancel",
            fg_color="#a0aec0",
            hover_color="#718096",
            text_color="white",
            width=150,
            command=self.switch_to_dashboard
        ).pack(pady=(5, 30))

        self.current_frame = backFrame


    def update_password_action(self):
        """Validates fields and updates the password via backend."""
        username = self.username_entry.get()
        current_pass = self.current_password_entry.get()
        new_pass = self.new_password_entry.get()
        confirm_pass = self.confirm_password_entry.get()

        # Call backend
        result_message = self.backend.handle_change_password(username, current_pass, new_pass, confirm_pass)

        # === SHOW RESULT ===
        result_label = ctk.CTkLabel(self.current_frame, text=result_message)
        if "successfully" in result_message.lower():
            result_label.configure(text_color="green")
        else:
            result_label.configure(text_color="red")
        result_label.pack(pady=(10, 5))

        if "successfully" in result_message.lower():
            # Optional: return to dashboard after short delay
            self.after(1500, self.switch_to_dashboard)

