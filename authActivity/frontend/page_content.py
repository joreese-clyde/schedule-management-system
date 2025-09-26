# page_content.py
import tkinter as tk
import customtkinter as ctk


class PageContent(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bg="#f5f5f5")
        self.current_frame = None

    def navigate(self, page_name):
        method = getattr(self, page_name, None)
        if method:
            method()

    def clear_frame(self):
        if self.current_frame:
            self.current_frame.destroy()
            self.current_frame = None

    def show_dashboard(self):
        self.clear_frame()
        frame = tk.Frame(self, bg="#e0e0e0")
        frame.pack(expand=True)
        tk.Label(frame, text="Dashboard", font=("Calibri", 20)).pack(expand=True)
        self.current_frame = frame

    def show_personal_info(self):
        self.clear_frame()
        frame = tk.Frame(self, bg="#e0e0e0")
        frame.pack(fill="both", expand=True)
        tk.Label(frame, text="Personal Information", font=("Calibri", 20)).pack(expand=True)
        self.current_frame = frame

    def show_create_sched(self):
        self.clear_frame()
        frame = tk.Frame(self, bg="#e0e0e0")
        frame.pack(fill="both", expand=True)
        tk.Label(frame, text="Create Schedule", font=("Calibri", 20)).pack(expand=True)
        self.current_frame = frame

    def show_schedule(self):
        self.clear_frame()
        frame = tk.Frame(self, bg="#e0e0e0")
        frame.pack(fill="both", expand=True)
        tk.Label(frame, text="Schedule", font=("Calibri", 20)).pack(expand=True)
        self.current_frame = frame

    def show_to_do(self):
        self.clear_frame()
        frame = tk.Frame(self, bg="#e0e0e0")
        frame.pack(fill="both", expand=True)
        tk.Label(frame, text="To Do", font=("Calibri", 20)).pack(expand=True)
        self.current_frame = frame

    def show_calendar(self):
        self.clear_frame()
        frame = tk.Frame(self, bg="#e0e0e0")
        frame.pack(fill="both", expand=True)
        tk.Label(frame, text="Calendar", font=("Calibri", 20)).pack(expand=True)
        self.current_frame = frame
