import tkinter as tk
import customtkinter
from PIL import ImageTk, Image
from customtkinter import CTkImage
from authActivity.backend.UserAccount import UserAccount
from authActivity.frontend.auth import Auth


class contentsFrame(Auth):
    def __init__(self):
        super().__init__()
        
        def show_dashboard(self):
        self.clear_frame()
        self.show_sidebarFrame()
        contentFrame = tk.Frame(self.backFrame, bg="#e0e0e0", borderwidth=1, relief="raised", height=60)
        contentFrame.pack(fill="both", side="right", expand=True)
        
        tk.Label(contentFrame, text="Dashboard", font=("Calibri", 20)).pack(fill="x", expand=True)
        
        
        
        self.current_frame = self.backFrame
        
        
    def show_personal_info(self):
        self.clear_frame()
        self.show_sidebarFrame()
        contentFrame = tk.Frame(self.backFrame, bg="#e0e0e0", borderwidth=1, relief="raised", height=60)
        contentFrame.pack(fill="both", side="right", expand=True)
        
        tk.Label(contentFrame, text="Personal Information", font=("Calibri", 20)).pack(fill="x", expand=True)
        
                
        self.current_frame = self.backFrame
        
    def show_create_sched(self):
        self.clear_frame()
        self.show_sidebarFrame()
        contentFrame = tk.Frame(self.backFrame, bg="#e0e0e0", borderwidth=1, relief="raised", height=60)
        contentFrame.pack(fill="both", side="right", expand=True)

        tk.Label(contentFrame, text="Create Schedule", font=("Calibri", 20)).pack(fill="x", expand=True)
             
        
        self.current_frame = self.backFrame
        
    def show_schedule(self):
        self.clear_frame()
        self.show_sidebarFrame()
        contentFrame = tk.Frame(self.backFrame, bg="#e0e0e0", borderwidth=1, relief="raised", height=60)
        contentFrame.pack(fill="both", side="right", expand=True)
        
        tk.Label(contentFrame, text="Schedule", font=("Calibri", 20)).pack(fill="x", expand=True)
        
               
        self.current_frame = self.backFrame
        
        
    def show_to_do(self):
        self.clear_frame()
        self.show_sidebarFrame()
        contentFrame = tk.Frame(self.backFrame, bg="#e0e0e0", borderwidth=1, relief="raised", height=60)
        contentFrame.pack(fill="both", side="right", expand=True)
        
        tk.Label(contentFrame, text="To Do", font=("Calibri", 20)).pack(fill="x", expand=True)
        
        
        self.current_frame = self.backFrame
        
    def show_calendar(self):
        self.clear_frame()
        self.show_sidebarFrame()
        contentFrame = tk.Frame(self.backFrame, bg="#e0e0e0", borderwidth=1, relief="raised", height=60)
        contentFrame.pack(fill="both", side="right", expand=True)
        
        tk.Label(contentFrame, text="Calendar", font=("Calibri", 20)).pack(fill="x", expand=True)
        
        
        self.current_frame = self.backFrame