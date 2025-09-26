# page_content.py
import customtkinter as ctk


class PageContent(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#f5f5f5")
        self.current_frame = None

    def navigate(self, method_name):
        getattr(self, method_name, lambda: None)()

    def clear_frame(self):
        if self.current_frame:
            self.current_frame.destroy()
            self.current_frame = None

    def show_dashboard(self):
        self.clear_frame()
        frame = ctk.CTkFrame(self, fg_color="#e0e0e0")
        frame.pack(fill="both", expand=True)
        ctk.CTkLabel(frame, text="Dashboard", text_color="black", font=("Calibri", 20)).pack(expand=True)
        self.current_frame = frame

    def show_personal_info(self):
        self.clear_frame()
        frame = ctk.CTkFrame(self, fg_color="#e0e0e0")
        frame.pack(fill="both", expand=True)
        ctk.CTkLabel(frame, text="Personal Information", text_color="black", font=("Calibri", 20)).pack(expand=True)
        self.current_frame = frame

    def show_create_sched(self):
        self.clear_frame()
        frame = ctk.CTkFrame(self, fg_color="#e0e0e0")
        frame.pack(fill="both", expand=True)
        ctk.CTkLabel(frame, text="Create Schedule", text_color="black", font=("Calibri", 20)).pack(expand=True)
        self.current_frame = frame

    def show_schedule(self):
        self.clear_frame()
        frame = ctk.CTkFrame(self, fg_color="#e0e0e0")
        frame.pack(fill="both", expand=True)
        ctk.CTkLabel(frame, text="Schedule", text_color="black", font=("Calibri", 20)).pack(expand=True)
        self.current_frame = frame

    def show_to_do(self):
        self.clear_frame()
        frame = ctk.CTkFrame(self, fg_color="#e0e0e0")
        frame.pack(fill="both", expand=True)
        ctk.CTkLabel(frame, text="To Do", text_color="black", font=("Calibri", 20)).pack(expand=True)
        self.current_frame = frame

    def show_calendar(self):
        self.clear_frame()
        frame = ctk.CTkFrame(self, fg_color="#e0e0e0")
        frame.pack(fill="both", expand=True)
        ctk.CTkLabel(frame, text="Calendar", text_color="black", font=("Calibri", 20)).pack(expand=True)
        self.current_frame = frame
