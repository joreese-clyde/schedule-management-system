#standard library
import tkinter as tk

#third-party
import customtkinter as ctk
from PIL import ImageTk, Image

#local imports
from authActivity.frontend.page_content import PageContent



class Bar(tk.Frame):
    def __init__(self, master, on_logout):
        super().__init__(master, bg="#f5f5f5")
        self.current_frame = None
        self.on_logout = on_logout
        
        #background frame
        self.backFrame = tk.Frame(self, bg="#333333", borderwidth=1, relief="raised")
        self.backFrame.pack(fill="both", expand=True)
        #left sidebar frame
        self.sidebarFrame = tk.Frame(self.backFrame, bg="#ffffff", borderwidth=1, relief="raised", width=200)
        self.sidebarFrame.pack(fill="y", side="left")
        self.sidebarFrame.pack_propagate(False)
        #topbar frame
        self.topbarFrame = tk.Frame(self.backFrame, bg="#ffffff", borderwidth=1, relief="raised", height=60)
        self.topbarFrame.pack(fill="x", side="top")
        self.topbarFrame.pack_propagate(False)
        #content frame
        self.contentFrame = tk.Frame(self.backFrame, bg="#e0e0e0", borderwidth=1, relief="raised")
        self.contentFrame.pack(fill="both", side="right", expand=True)
        self.page_content = PageContent(self.contentFrame)
        self.page_content.pack(fill="both", side="right", expand=True)
        self.page_content.show_dashboard()
        
        
        
        
    def clear_frame(self):
        if self.current_frame is not None:
            self.current_frame.destroy()
            self.current_frame = None
        
    def handle_logout(self):
        if self.on_logout:   # fire callback
            self.on_logout()       
         
    def bar_leftFrame(self):
        color1 = "#ffffff"
        design = ctk.CTkLabel(self.sidebarFrame, text="design/logo", text_color="black", width=150, height=40, 
            fg_color=color1, anchor="w", font=("Ubuntu", 20))
        design.grid(row=0, column=0, padx=(0, 0), pady=(20, 5))
            
        button_names = [
            ("Dashboard", self.page_content.show_dashboard),
            ("Personal Information", self.page_content.show_personal_info),
            ("Create Schedule", self.page_content.show_create_sched),
            ("Schedule", self.page_content.show_schedule),
            ("To Do", self.page_content.show_to_do),
            ("Calendar", self.page_content.show_calendar),
        ]
        icons = [
            "assets/images/sidebar_icons/home1.png",
            "assets/images/sidebar_icons/personal_info2.png",
            "assets/images/sidebar_icons/create1.png",
            "assets/images/sidebar_icons/schedule2.png",
            "assets/images/sidebar_icons/to-do-list1.png",
            "assets/images/sidebar_icons/calendar1.png",
        ]
        index = 0
        for text, method_name in button_names:
            icon_img = Image.open(icons[index]).resize((20, 20))
            picture = ImageTk.PhotoImage(icon_img)

            pic_label = tk.Label(self.sidebarFrame, image=picture, bg=color1)
            pic_label.image = picture
            pic_label.grid(row=index + 1, column=0, padx=(20, 0), sticky="w")
            

            btn = ctk.CTkButton(self.sidebarFrame, text=text, text_color="black", hover_color=color1, width=155, height=40, 
                fg_color=color1, cursor="hand2", anchor="w",
                                command=method_name)
            btn.grid(row=index + 1, column=0, padx=(60, 0), pady=5)


            btn.bind("<Enter>", lambda e, b=btn: b.configure(text_color="blue"))
            btn.bind("<Leave>", lambda e, b=btn: b.configure(text_color="black"))
        
            index += 1
        
        ctk.CTkButton(self.sidebarFrame, text="logout",
            fg_color="#4c40f7", hover_color="#003a92", width=100, height=30,
            command=self.handle_logout).pack(padx=20, pady=20, side="bottom") # command=self.show_login
        
        
        self.bar_topFrame()
        
    def bar_topFrame(self):
        
        ctk.CTkLabel(self.topbarFrame, text="Topbar", text_color="black", width=150, height=40, 
            fg_color="#ffffff", anchor="w", font=("Ubuntu", 20)).pack(expand=True)
   
   
#-----------------------------------------------------------------------------------------------------------------------------------------------
    