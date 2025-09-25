import tkinter as tk
from utils.center_window import center_window
from authActivity.frontend.auth import Auth
from authActivity.frontend.bar import Bar

class MyApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Schedule Management System")
        center_window(self, 1400, 900)

        # Create both frames, but only show one at a time
        self.auth_frame = Auth(self, on_login_success=self.show_dashboard)
        self.bar_frame = Bar(self, on_logout=self.show_auth)

        # Show login (Auth) first
        self.auth_frame.pack(fill="both", expand=True)

    def show_dashboard(self):
        """Hide auth, show dashboard after successful login"""
        self.auth_frame.pack_forget()
        self.bar_frame.pack(fill="both", expand=True)
        self.bar_frame.bar_leftFrame()  # if you want sidebar content

    def show_auth(self):
        """Hide dashboard, go back to auth (logout)"""
        self.bar_frame.pack_forget()
        self.auth_frame.destroy()
        self.auth_frame = Auth(self, on_login_success=self.show_dashboard)
        self.auth_frame.pack(fill="both", expand=True)

def main():
    app = MyApp()
    app.mainloop()

if __name__ == "__main__":
    main()
