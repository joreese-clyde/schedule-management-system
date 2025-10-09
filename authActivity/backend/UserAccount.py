class UserAccount:
    def __init__(self):
        self.accounts = {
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
            #         'task_0': {
            #             'title': "Today's deadline",
            #             'month': 'October',
            #             'day': '6',
            #             'year': '2025',
            #             'hour': '12',
            #             'minutes': '23',
            #             'period': 'AM',
            #             'description': 'OH NOOO!!'
            #         }
            #     }
            # }
        }
        self.current_user = None

    def register(self, username, password):
        if len(password) < 6:
            return "Password should be at least 6 characters"

        if username in self.accounts:
            return "User already exists"
        else:
            user_id = len(self.accounts) + 1
            self.accounts[username] = {
                "u_account": {
                    "user_id": user_id,
                    "username": username,
                    "password": password
                },
                "personal_info": {
                    "status": None,
                    "full_name": None,
                    "personal_gmail": None
                },
                "student_info": {
                    "smc_gmail": None,
                    "student_id": None,
                    "course": None,
                    "year_level": None,
                    "days_present": None,
                    "days_absent": None,
                    
                },
                "subject_info": {},
                "schedule": [],
                "to_do_list": [],
                "task": {}
            }
            #check 
            print(self.accounts)
            return "Registration successful"

    def login(self, username, password):
        if username in self.accounts and self.accounts[username]["u_account"]["password"] == password:
            self.current_user = username
            #check 
            print(self.current_user)
            return "Login successful"
        elif username in self.accounts:
            return "Wrong password"
        else:
            return "User not found"

    def forgot_password(self, username, new_pass, confirm_pass):
        if not username or not new_pass or not confirm_pass:
            return "Please fill in all fields!"

        # Manually check each account
        user_found = None
        for acc_name in self.accounts:  
            acc_data = self.accounts[acc_name]
            if acc_data["u_account"]["username"] == username: 
                user_found = acc_data
                break

        if not user_found:
            return "Username not found!"

        if new_pass != confirm_pass:
            return "Passwords do not match!"

        if len(new_pass) < 6:
            return "Password should be at least 6 characters!"

        user_found["u_account"]["password"] = new_pass
        print(f"Password updated for user: {username}") 
        return "Password successfully updated!"
    
    def logout(self):
            self.current_user = None
            return "Logged out!"
    
    
    def save_user_task(self, title, month, day, year, hour, minutes, period, description):
        
        task_num = len(self.accounts[self.current_user]["task"])
        task_id = f"task_{task_num}"
        
        task_data = {
            "title": title,
            "month": month,
            "day": day,
            "year": year,
            "hour": hour,
            "minutes": minutes,
            "period": period,
            "description": description  
        }
        
        self.accounts[self.current_user]["task"][task_id] = task_data
        #check
        print(self.accounts)
        
    def edit_user_task(self, title, month, day, year, hour, minutes, period, description, task_id):
        task = self.accounts[self.current_user]["task"][task_id]
        #check
        print(task)
        task["title"] = title
        task["month"] = month
        task["day"] = day
        task["year"] = year
        task["hour"] = hour
        task["minutes"] = minutes
        task["period"] = period
        task["description"] = description
        #check
        print(task)
        
        
    def save_user_schedule(self, teacher_name, subject_name, subject_code, subject_section, time_start, time_end, day1, day2, units, room, color):
        
        weeks = ["Monday" ,"Tuesday" ,"Wednesday" ,"Thursday" ,"Friday" ,"Saturday" , "None (once a week)"]

        time_sched = [
            "07:30 AM", "08:00 AM", "08:30 AM", "09:00 AM", "09:30 AM",
            "10:00 AM", "10:30 AM", "11:00 AM", "11:30 AM", "12:00 PM",
            "12:30 PM", "01:00 PM", "01:30 PM", "02:00 PM", "02:30 PM",
            "03:00 PM", "03:30 PM", "04:00 PM", "04:30 PM", "05:00 PM",
            "05:30 PM", "06:00 PM", "06:30 PM", "07:00 PM", "07:30 PM"
        ]
        
        #Conversion for get the value of rows, column, and rowspan
        if time_start and time_end in time_sched and day1 and day2 in weeks:
            #To get row
            index_time1 = time_sched.index(time_start)
            index_time2 = time_sched.index(time_end)
            if index_time2 > index_time1:
                rw = index_time1 + 1
                print("row", rw)
                
                #To get column
                index_day1 = weeks.index(day1)
                index_day2 = weeks.index(day2)
                cl_a = index_day1 + 1
                cl_b = index_day2 + 1
                if index_day2 == 6 or index_day1 == index_day2:
                    index_day2 = None
                    cl_b = None

                print("column", cl_a,"and column", cl_b)
        
                #To get rowspan
                rowspan = index_time2 - index_time1
                rspan = rowspan + 1
                
                print("rowspan", rspan)
                

                height = rspan * 65

                print("height", height)
                sub_num = len(self.accounts[self.current_user]["subject_info"])
                sub_id = f"subject_{sub_num}"
                
                
                sub_data = {
                    "teacher_name": teacher_name,
                    "subject_name": subject_name,
                    "subject_code": subject_code,
                    "section": subject_section,
                    "time_start": time_start,
                    "time_end": time_end,
                    "day1": day1,
                    "day2": day2,
                    "room": units,
                    "units": room,
                    "sched_color": color,
                    "row": rw,
                    "columnA": cl_a,
                    "columnB": cl_b,
                    "rowspan": rspan,
                    "height": height
                }
                self.accounts[self.current_user]["subject_info"][sub_id] = sub_data
                #check
                #print(self.accounts)
            elif index_time2 == index_time1:
                print("Invalid timetable. Please check for any mistakes.")
            elif index_time2 < index_time1:
                print("Invalid timetable. Please check for any mistakes.")
        else:
            print("Invalid timetable. Please check for any mistakes.")
        
        
 