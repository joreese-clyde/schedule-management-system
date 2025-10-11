class UserAccount:
    def __init__(self):
        self.accounts = {'asd': 
                            {
                            'u_account': {
                                'user_id': 1, 
                                'username': 'asd', 
                                'password': 'asdasd'
                            }, 
                            'personal_info': {
                                'status': None, 
                                'full_name': None, 
                                'personal_gmail': None
                            }, 
                            'student_info': {
                                'smc_gmail': None, 
                                'student_id': None, 
                                'course': None, 
                                'year_level': None, 
                                'days_present': None, 
                                'days_absent': None
                            }, 
                            'subject_info': [{
                                'teacher_info': {
                                    'teacher_name': None, 
                                    'teacher_smc_gmail': None, 
                                    'teacher_id': None
                                }, 
                                'subject_name': None, 
                                'subject_code': None, 
                                'section': None, 
                                'time': None, 
                                'day': None, 
                                'room': None, 
                                'units': None
                                }], 
                            'schedule': [], 
                            'to_do_list': [], 
                            'task': [{
                                'title': "Today's deadline",
                                'month': 'October', 
                                'day': '6', 
                                'year': '2025', 
                                'hour': '12', 
                                'minutes': '23', 
                                'period': 'AM', 
                                'description': 'OH NOOO!!'
                                }]
                            }
                        }
        self.current_user = None



            # 'asd': {
            #     'u_account': {
            #         'user_id': 1,
            #         'username': 'asd',
            #         'password': 'asdasd'
            #     },
            #     'personal_info': {
            #         'status': None,
            #         'full_name': None,
            #         'personal_gmail': None
            #     },
            #     'student_info': {
            #         'smc_gmail': None,
            #         'student_id': None,
            #         'course': None,
            #         'year_level': None,
            #         'days_present': None,
            #         'days_absent': None
            #     },
            #     'subject_info': {
            #         'subject_0': {
            #             'teacher_name': 'Justine Cua',
            #             'subject_name': 'OOP',
            #             'subject_code': '123',
            #             'section': '321',
            #             'time_start': '07:30 AM',
            #             'time_end': '09:00 AM',
            #             'day1': 'Tuesday',
            #             'day2': 'Wednesday',
            #             'room': 'CC3',
            #             'units': '3',
            #             'sched_color': '#E0B0FF',
            #             "row": '6',
            #             "columnA": '1',
            #             "columnB": '2',
            #             "rowspan": '2',
            #             "height": '130'
            #         }
            #     },
            #     'schedule': [],
            #     'to_do_list': [],
            #     'task': {
            #         'task_1': {
            #             'title': 'adsd', 
            #              'month': 'October', 
            #              'day': '10', 
            #              'year': '2025', 
            #              'hour': 'asd', 
            #              'minutes': 'as', 
            #              'period': 'AM', 
            #              'description': 'dasdas'
            #              }, 
            #         'task_2': {
            #             'title': 'asd', 
            #              'month': 'October', 
            #              'day': '10', 
            #              'year': '2025', 
            #              'hour': 'asd', 
            #              'minutes': 'asd', 
            #              'period': 'AM', 
            #              'description': 'adsasd'
            #              }, 
            #         'task_3': {
            #             'title': 'NONO', 
            #             'month': 'October', 
            #             'day': '10', 
            #             'year': '2025', 
            #             'hour': 'asd', 
            #             'minutes': 'asd', 
            #             'period': 'AM', 
            #             'description': 'daadad'
            #         }
                    
            #     }
            # }






# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 


            # ctk.CTkLabel(scroll, text="Subject Code", text_color="#606060", font=("Ubuntu", 12)).grid(row=12, column=0, sticky="w", padx=20)
            
            # subject_code = ctk.CTkEntry(scroll, placeholder_text="Add code", text_color="black", fg_color=color1, border_width=1, 
            #                      border_color="#e6e6e6", font=("Arial", 15), width=400, height=45)
            # subject_code.grid(row=13, column=0, padx=20, pady=(0, 10), sticky="w")
            
            # ctk.CTkLabel(scroll, text="Section", text_color="#606060", font=("Ubuntu", 12)).grid(row=14, column=0, sticky="w", padx=20)
            
            # subject_section = ctk.CTkEntry(scroll, placeholder_text="Add section", text_color="black", fg_color=color1, border_width=1, 
            #                      border_color="#e6e6e6", font=("Arial", 15), width=400, height=45)
            # subject_section.grid(row=15, column=0, padx=20, pady=(0, 10), sticky="w")
            
            
            
            
            
            
            
            
 
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 

           
            
    def button_popup_option(self, button, color):
        pass
    #     color1 = "#ffffff"
    #     color2= "#ECF4FF"
    #     # Check if popup already exists
    #     if hasattr(self, "option_frame"):
    #         # If popup is visible and same button clicked → hide it
    #         if getattr(self, "option_popup_visible", False) and getattr(self, "last_button_clicked", None) == button:
    #             self.option_frame.place_forget()
    #             self.option_popup_visible = False
    #             return
    #         else:
    #             # Hide popup before moving it
    #             self.option_frame.place_forget()

    #     # Mark this button as last clicked
    #     self.last_button_clicked = button
    #     self.option_popup_visible = True

    #     # Get button position
    #     bx = button.winfo_rootx() - self.winfo_rootx()  # X relative to parent
    #     by = button.winfo_rooty() - self.winfo_rooty()
    #     bw = button.winfo_width()
    #     bh = button.winfo_height()

    #     # Create popup frame (if not exists yet)
    #     if not hasattr(self, "option_frame"):
    #         self.option_frame = ctk.CTkFrame(self, fg_color=color1, corner_radius=12)

    #     # Place it below the button
    #     self.option_frame.place(x=bx+5, y=by+7)

    #     # Clear old widgets before adding new (optional)
    #     for widget in self.option_frame.winfo_children():
    #         widget.destroy()

    #     # Example popup content
    #     ctk.CTkButton(self.option_frame, text="View Info", text_color="black", fg_color=color2, height=20, width=100, 
    #                   font=("Ubuntu", 12, "bold"), anchor="w", bg_color=color, hover_color=color2
    #                   ).grid(row=0, column=0)

    #     ctk.CTkButton(self.option_frame, text="Edit", text_color="black", fg_color=color2, height=20, width=100, 
    #                   font=("Ubuntu", 12, "bold"), anchor="w", bg_color=color, hover_color=color2
    #                   ).grid(row=1, column=0)
    
    #     ctk.CTkButton(self.option_frame, text="Delete", text_color="black", fg_color=color2, height=20, width=100, 
    #                   font=("Ubuntu", 12, "bold"), anchor="w", bg_color=color, hover_color=color2
    #                   ).grid(row=1, column=0)