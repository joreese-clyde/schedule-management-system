class UserAccount:
    def __init__(self):
        self.accounts = {
        #     'asd': 
        #                     {
        #                     'u_account': {
        #                         'user_id': 1, 
        #                         'username': 'asd', 
        #                         'password': 'asdasd'
        #                     }, 
        #                     'personal_info': {
        #                         'status': None, 
        #                         'full_name': None, 
        #                         'personal_gmail': None
        #                     }, 
        #                     'student_info': {
        #                         'smc_gmail': None, 
        #                         'student_id': None, 
        #                         'course': None, 
        #                         'year_level': None, 
        #                         'days_present': None, 
        #                         'days_absent': None
        #                     }, 
        #                     'subject_info': [{
        #                         'teacher_info': {
        #                             'teacher_name': None, 
        #                             'teacher_smc_gmail': None, 
        #                             'teacher_id': None
        #                         }, 
        #                         'subject_name': None, 
        #                         'subject_code': None, 
        #                         'section': None, 
        #                         'time': None, 
        #                         'day': None, 
        #                         'room': None, 
        #                         'units': None
        #                         }], 
        #                     'schedule': [], 
        #                     'to_do_list': [], 
        #                     'task': {
        #                         "task_0": {
        #                             'title': "Today's deadline",
        #                             'month': 'October', 
        #                             'day': '6', 
        #                             'year': '2025', 
        #                             'hour': '12', 
        #                             'minutes': '23', 
        #                             'period': 'AM', 
        #                             'description': 'OH NOOO!!'
        #                         }}
        #                     }
                        }
        self.current_user = 'asd'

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
                "subject_info": [
                    {
                        "teacher_info": {
                            "teacher_name": None,
                            "teacher_smc_gmail": None,
                            "teacher_id": None,
                        },    
                        "subject_name": None,
                        "subject_code": None,
                        "section": None,
                        "time": None,
                        "day": None,
                        "room": None,
                        "units": None
                    }
                ],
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