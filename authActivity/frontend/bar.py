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
        self.page_content = PageContent(self)
        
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
        
        self.bar_leftFrame()
    def clear_frame(self):
        if self.current_frame is not None:
            self.current_frame.destroy()
            self.current_frame = None
            

         
    def bar_leftFrame(self):
    
        
        sidecolor = "#ffffff"
        # Sidebar (left side)

        design = ctk.CTkButton(self.sidebarFrame, text="design/logo", text_color="black", hover_color=sidecolor, width=150, height=40, 
            fg_color=sidecolor, cursor="hand2", anchor="w", font=("Ubuntu", 20))
        design.grid(row=0, column=0, padx=(0, 0), pady=(20, 5))
          
          
        # button_names = ["Dashboard", "Personal Information", "Create Schedule", "Schedule", "To Do", "Calendar", ]  
        button_names = [
            ("Dashboard", "show_dashboard"),
            ("Personal Information", "show_personal_info"),
            ("Create Schedule", "show_create_sched"),
            ("Schedule", "show_schedule"),
            ("To Do", "show_to_do"),
            ("Calendar", "show_calendar"),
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

            pic_label = tk.Label(self.sidebarFrame, image=picture, bg=sidecolor)
            pic_label.image = picture
            pic_label.grid(row=index + 1, column=0, padx=(20, 0), sticky="w")
            

            btn = ctk.CTkButton(self.sidebarFrame, text=text, text_color="black", hover_color=sidecolor, width=155, height=40, 
                fg_color=sidecolor, cursor="hand2", anchor="w",
                                command=lambda m=method_name: self.page_content.navigate(m))
            btn.grid(row=index + 1, column=0, padx=(60, 0), pady=5)


            btn.bind("<Enter>", lambda e, b=btn: b.configure(text_color="blue"))
            btn.bind("<Leave>", lambda e, b=btn: b.configure(text_color="black"))
        
            index += 1
        
        ctk.CTkButton(self.sidebarFrame, text="logout",
            fg_color="#4c40f7", hover_color="#003a92", width=100, height=30,
            command=self.on_logout).pack(padx=20, pady=20, side="bottom") # command=self.show_login
        

        self.bar_topFrame()
        self.page_content.show_dashboard()
        
    def bar_topFrame(self):
        # Topbar (spans across both columns)
        tk.Label(self.topbarFrame, text="Top Bar", font=("Calibri", 16)).pack(pady=10)
   
   
   
   
   
#-----------------------------------------------------------------------------------------------------------------------------------------------