import tkinter as tk
import customtkinter as ctk
from datetime import datetime
import calendar

# from CTkDatePicker.CTkDatePicker.ctk_date_picker import CTkDatePicker

from PIL import Image
from utils.resource_path import resource_path

class ShowToDoPage(ctk.CTkFrame):
    def __init__(self, master, backend):
        super().__init__(master, fg_color="#f0f0f0")
        self.current_frame = None
        self.backend = backend

        
              
# initializing ↑ ↑ ↑ ↑ ↑  - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
            
    def show_page(self, name):
        if name in "show_to_do":
            self.show_to_do()
      
    def clear_frame(self):

        for widget in self.winfo_children():
            widget.destroy()
        self.current_frame = None
        
    def testing_function(self, name):
        print(name, "button is working!")
              
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

    def create_task(self):
        color1 = "#ffffff"
        color2 = "#f0f0f0"
        if hasattr(self, "create_task_visible") and self.create_task_visible:
            # Hide safely if frames exist
            if hasattr(self, "create_to_do"):
                self.create_to_do.place_forget()
            if hasattr(self, "overlay"):
                self.overlay.place_forget()
            self.create_task_visible = False

        else:
            self.create_task_visible = True

            # Overlay background (dark transparent frame)
            self.overlay = ctk.CTkFrame(self, fg_color=("transparent"))
            self.overlay.place(relx=0, rely=0, relwidth=1, relheight=1)

            # Popup frame
            self.create_to_do = ctk.CTkFrame(self.overlay, fg_color=color1,corner_radius=15)
            self.create_to_do.pack(pady=20)
            
            width_setting = ctk.CTkButton(self.create_to_do, text="×", text_color="#8B8989", height=20, width=15, font=("Ubuntu", 20),
                                           fg_color=color1, hover_color="#DADADA", corner_radius=100, anchor="ew",
                                           command=self.create_task)
            width_setting.grid(row=0, column=0, pady=10, sticky="e")
            
            title = ctk.CTkEntry(self.create_to_do, placeholder_text="Title", text_color="black", fg_color=color1, border_width=1, 
                                 border_color="#e6e6e6", font=("Arial", 13), width=400, height=45)
            title.grid(row=1, column=0, padx=20, pady=(0, 10), columnspan=4, sticky="w")
            
            month = [calendar.month_name[m] for m in range(1, 13)]
            month_opt = ctk.CTkOptionMenu(self.create_to_do, values=month, fg_color="#f1f1f1", text_color="black", font=("Arial", 13),
                                         button_color="#ACACAC", button_hover_color="#DADADA", 
                                         dropdown_fg_color=color1, dropdown_text_color="black")
            month_opt.set(calendar.month_name[datetime.now().month])
            month_opt.grid(row=2, column=0, padx=(20, 0), pady=10, sticky="w")

            day = [str(d) for d in range(1, 32)]
            day_opt = ctk.CTkOptionMenu(self.create_to_do, values=day, fg_color="#f1f1f1", text_color="black", font=("Arial", 13),
                                         button_color="#ACACAC", button_hover_color="#DADADA", width=70,
                                         dropdown_fg_color=color1, dropdown_text_color="black")
            day_opt.set(str(datetime.now().day))
            day_opt.grid(row=2, column=0, padx=(200, 0), pady=10, sticky="w")

            year = [str(y) for y in range(2010, datetime.now().year + 11)]
            year_opt = ctk.CTkOptionMenu(self.create_to_do, values=year, fg_color="#f1f1f1", text_color="black", font=("Arial", 13),
                                         button_color="#ACACAC", button_hover_color="#DADADA", width=90,
                                         dropdown_fg_color=color1, dropdown_text_color="black")
            year_opt.set(str(datetime.now().year))
            year_opt.grid(row=2, column=0, padx=(300, 0), pady=10, sticky="w")
            
            
            hour = ctk.CTkEntry(self.create_to_do, placeholder_text="h", text_color="black", fg_color=color1, border_width=1, 
                                border_color="#e6e6e6", font=("Arial", 13), width=90, height=30)
            hour.grid(row=3, column=0, padx=(20, 0), pady=10, sticky="w")
            
            colon = ctk.CTkLabel(self.create_to_do, text=":", text_color="black")
            colon.grid(row=3, column=0, padx=(118, 0), pady=10, sticky="w")
            
            minutes = ctk.CTkEntry(self.create_to_do, placeholder_text="m", text_color="black", fg_color=color1, border_width=1, 
                                 border_color="#e6e6e6", font=("Arial", 13), width=90, height=30)
            minutes.grid(row=3, column=0, padx=(130, 0), pady=10, sticky="w")
            
            

            period = ctk.CTkOptionMenu(self.create_to_do, values=["AM", "PM"], fg_color="#f1f1f1", text_color="black", font=("Arial", 13),
                                         button_color="#ACACAC", button_hover_color="#DADADA", width=90,
                                         dropdown_fg_color=color1, dropdown_text_color="black")
            period.grid(row=3, column=0, padx=(240, 0), pady=10, sticky="w")


            description = ctk.CTkEntry(self.create_to_do, placeholder_text="Description", text_color="black", width=400, height=45, 
                                       fg_color=color1, border_width=1, font=("Arial", 13),
                                         border_color="#e6e6e6", corner_radius=10)
            description.grid(row=4, column=0, padx=(20, 0), pady=(10, 30))
            
            
            
            


        
              
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
  
    def show_to_do(self):
        self.clear_frame()
        color1 = "#ffffff"

        
        taskFrame = ctk.CTkFrame(self, fg_color=color1, corner_radius=15)
        taskFrame.pack(pady=20)

        #Width setting
        ctk.CTkLabel(taskFrame, text="", width=700, height=1).grid(row=0, column=0)
        
        
        label = ctk.CTkLabel(taskFrame, text="My Tasks", text_color="black", font=("Ubuntu", 18, "bold"))
        label.grid(row=0, column=0, sticky="w", padx=(20, 0), pady=15)
        
        openf_icon = Image.open(resource_path("assets/images/main_contents/to_do_icons/no_task.png"))
        icon_img = ctk.CTkImage(light_image=openf_icon, dark_image=openf_icon, size=(100, 100))
        
        note = ctk.CTkLabel(taskFrame, image=icon_img, text="        ", compound="right")
        note.grid(row=1, column=0, pady=(50, 5))
        
        note = ctk.CTkLabel(taskFrame, text="No tasks yet", text_color="#8B8989", font=("Ubuntu", 15))
        note.grid(row=2, column=0, pady=(10, 100))


        
        
        
        
        self.current_frame = self
        return self