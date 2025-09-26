#standard library
import tkinter as tk
from utils.center_window import center_window


#local imports
from authActivity.frontend.auth import Auth
from authActivity.frontend.bar import Bar
from authActivity.frontend.page_content import PageContent

class MyApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Schedule Management System")
        center_window(self, 1400, 900)

        #Auth screen
        self.auth_frame = Auth(self, on_login_success=self.show_dashboard)
        self.bar_frame = Bar(self, on_logout=self.show_auth)

        # Show Auth first
        self.auth_frame.pack(fill="both", expand=True)

    def show_dashboard(self):
        self.auth_frame.pack_forget()
        self.bar_frame.pack(fill="both", expand=True)



    def show_auth(self):
        self.bar_frame.pack_forget()
        #reset frame after logout
        self.auth_frame.destroy()
        self.auth_frame = Auth(self, on_login_success=self.show_dashboard)
        self.auth_frame.pack(fill="both", expand=True)
        
    def navigate_to(self, page_name):
        self.page_content.navigate(page_name)

def main():
    app = MyApp()
    app.mainloop()

if __name__ == "__main__":
    main()
