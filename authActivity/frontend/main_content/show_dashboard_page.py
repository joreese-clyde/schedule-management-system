import tkinter as tk
import customtkinter as ctk
from PIL import Image
from utils.resource_path import resource_path  # Make sure this exists in your project


class ShowDashboardPage(ctk.CTkFrame):
    def __init__(self, master, backend, first_name="", last_name=""):
        super().__init__(master, fg_color="#f0f0f0")
        self.current_frame = None
        self.backend = backend
        self.first_name = first_name
        self.last_name = last_name

    def show_page(self, name):
        if name == "show_dashboard":
            self.show_dashboard()

    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()
        self.current_frame = None

    def testing_function(self, name):
        print(name, "button is working!")


    def show_dashboard(self):
        # Clear any previous frames
        self.clear_frame()

        # Colors
        main_color = "#ffffff"
        profile_color = "#DBDBDB"

        # Main frame
        mainFrame = ctk.CTkFrame(self, fg_color=main_color)
        mainFrame.pack(fill="both", expand=True)  # use 'both' to fill X and Y

        # Placeholder label (DO NOT REMOVE)
        ctk.CTkLabel(mainFrame, text="4", width=1300,corner_radius=20).pack()

        # Profile frame
        profileFrame = ctk.CTkFrame(mainFrame, fg_color=profile_color)
        profileFrame.pack(fill="x", padx=70, pady=30)

        # Profile picture
        openf_pfp = Image.open(resource_path("assets/images/user.png"))
        pfp_img = ctk.CTkImage(light_image=openf_pfp, dark_image=openf_pfp, size=(180, 180))
        pfp_label = ctk.CTkLabel(profileFrame, image=pfp_img, text="")
        pfp_label.grid(row=0, column=0, padx=20, pady=20)

        # Dynamic greeting
        if hasattr(self, "first_name") and hasattr(self, "last_name") and self.first_name and self.last_name:
            greeting_text = f"Mabuhay! {self.first_name} {self.last_name}"
        else:
            greeting_text = "Mabuhay! Guest"

        name_label = ctk.CTkLabel(
            profileFrame,
            text=greeting_text,
            text_color="black",
            font=("Ubuntu", 45),
            anchor="w"
        )
        name_label.grid(row=0, column=1, sticky="s", pady=(20, 70), padx=10)
       

        # self.full_name = tk.IntVar(value=0)  
        # full_name = ctk.CTkLabel(
        #     profileFrame,
        #     text=f"ngalan full name",
        #     text_color="black",
        #     font=("Times New Roman", 22, "bold"),
        #     anchor="e"
        # )
        # full_name.grid(row=10, column=0, sticky="e", padx=10, pady=(0, 0))


          # ======== Dashboard Notification Boxes Section ======== #
        boxes_frame = ctk.CTkFrame(mainFrame, fg_color=main_color)
        boxes_frame.pack(fill="both", expand=True, padx=40, pady=(10, 30))

        boxes_frame.grid_columnconfigure((0, 1), weight=1)
        boxes_frame.grid_rowconfigure((0, 1), weight=1)

        box_color = "#f5f5f5"

        # --- Variables for dynamic messages ---
        self.pending_task = tk.StringVar(value="You have a pending task of: 0")
        self.accomplishment = tk.StringVar(value="You have accomplished: 0")
        self.notice = tk.StringVar(value="You have new notices: 0")
        self.announcement = tk.StringVar(value="You have announcements: 0")

      
        self.books_borrowed = tk.IntVar(value=0)

        # Function to create box with text message
        def create_box(parent, row, col, title, variable, include_books=False):
            frame = ctk.CTkFrame(parent, fg_color=box_color, corner_radius=20)
            frame.grid(row=row, column=col, padx=30, pady=30, sticky="nsew")

            # Box title
            title_label = ctk.CTkLabel(frame, text=title, text_color="black", font=("Ubuntu", 24, "bold"))
            title_label.pack(pady=(20, 10))

            # Notification message
            message_label = ctk.CTkLabel(frame, textvariable=variable, text_color="#1E90FF", font=("Ubuntu", 20))
            message_label.pack(pady=(10, 10))

            # ✅ Books Borrowed under Pending Task only
            if include_books:
                self.books_label = ctk.CTkLabel(
                    frame,
                    text=f"Books Borrowed: {self.books_borrowed.get()}",
                    text_color="black",
                    font=("Ubuntu", 18)
                )
                self.books_label.pack(pady=(0, 20))

            return frame

        # --- Create four dashboard boxes ---
        box1 = create_box(boxes_frame, 0, 0, "Pending Task", self.pending_task, include_books=True)
        box2 = create_box(boxes_frame, 0, 1, "Accomplishment", self.accomplishment)
        box3 = create_box(boxes_frame, 1, 0, "Notice", self.notice)
        box4 = create_box(boxes_frame, 1, 1, "Announcement", self.announcement)

        # ✅ Function to update books borrowed and announcement dynamically
        def update_books_borrowed(new_value):
            self.books_borrowed.set(new_value)
            self.books_label.configure(text=f"Books Borrowed: {self.books_borrowed.get()}")

            # When borrowed books > 20 → update announcement
            if self.books_borrowed.get() > 20:
                self.announcement.set("You are done in books!")
            else:
                self.announcement.set("You have announcements: 0")


        update_books_borrowed(5)    # Initial value for testing
        update_books_borrowed(25)   # Test value to trigger announcement change

     