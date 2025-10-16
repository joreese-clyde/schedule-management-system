from datetime import datetime


class UserAccount:
    def __init__(self):
        self.borrowed_books = {}
        self.accounts = {
            # 'John': {
            #     'u_account': {
            #         'user_id': 1,
            #         'username': 'John',
            #         'password': 'asdasd'
            #     },
            #     "personal_info": {
            #             "status": None,
            #             "name": "Mark",
            #             "email": "John",
            #             "personal_gmail": None
            #         },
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
            #             "row": '1',
            #             "columnA": '1',
            #             "columnB": '2',
            #             "rowspan": '5',
            #             "height": '325'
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
            #              'hour': '11', 
            #              'minutes': '12', 
            #              'period': 'AM', 
            #              'description': 'dasdas',
            #              'status': 'missing'
            #              }, 
            #         'task_2': {
            #             'title': 'asd', 
            #              'month': 'October', 
            #              'day': '10', 
            #              'year': '2025', 
            #              'hour': '11', 
            #              'minutes': '13', 
            #              'period': 'AM', 
            #              'description': 'adsasd',
            #              'status': 'incomplete' 
            #              }, 
            #         'task_3': {
            #             'title': 'NONO', 
            #             'month': 'October', 
            #             'day': '10', 
            #             'year': '2025', 
            #             'hour': '11', 
            #             'minutes': '14', 
            #             'period': 'AM', 
            #             'description': 'daadad',
            #             'status': 'complete'
            #         }
                    
            #     }
            # }
        }
        self.current_user = None

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
    def register(self, name, email, username, password):
        # === VALIDATION ===
        name = name.strip()
        email = email.strip()
        username = username.strip()
        password = password.strip()

        if not name or not email:
            return "Name and Email cannot be empty"
        
        if "@" not in email or "." not in email:
            return "Invalid email format"

        if not username or not password:
            return "Username and Password cannot be empty"
        
        if len(password) < 6:
            return "Password should be at least 6 characters"

        if username in self.accounts:
            return "User already exists"

        # === CREATE ACCOUNT ===
        user_id = len(self.accounts) + 1

        self.accounts[username] = {
            "u_account": {
                "user_id": user_id,
                "username": username,
                "password": password
            },
            "personal_info": {
                "status": None,
                "name": name,
                "email": email,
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
            "task": {},
            "borrowed_books": [],
        }

        return "Registration successful"

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
    def login(self, username, password):
        if username in self.accounts and self.accounts[username]["u_account"]["password"] == password:
            self.current_user = username
            #check 
            print(self.current_user)
            return "Login successful"
        elif username in self.accounts:
            return "Wrong password"
        elif username == "" or password == "":
            return "Please fill in all fields"
        else:
            return "User not found"

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 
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

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
   
    def logout_user(self):
            self.current_user = None
            return "Logged out!"

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
   
    def save_user_task(self, title, month, day, year, hour, minutes, period, description):
        #Initialize a task ID number
        if "task_counter" not in self.accounts[self.current_user]:
            self.accounts[self.current_user]["task_counter"] = 0

        #Keeps increasing by 1
        self.accounts[self.current_user]["task_counter"] += 1
        task_id = f"task_{self.accounts[self.current_user]['task_counter']}"
        
        task_data = {
            "title": title,
            "month": month,
            "day": day,
            "year": year,
            "hour": hour,
            "minutes": minutes,
            "period": period,
            "description": description,
            "status": "incomplete"  
        }
        
        self.accounts[self.current_user]["task"][task_id] = task_data
        print(self.accounts[self.current_user])
        print()
        print(self.accounts[self.current_user]["task"])


# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
        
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

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
     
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
        if time_start in time_sched and time_end in time_sched and day1 in weeks and day2 in weeks:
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
                #Set the value to None if schedule is one a weekk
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
                
                #Initialize a task ID number
                if "sub_counter" not in self.accounts[self.current_user]:
                    self.accounts[self.current_user]["sub_counter"] = 0

                #Keeps increasing by 1
                self.accounts[self.current_user]["sub_counter"] += 1
                sub_id = f"subject_{self.accounts[self.current_user]['sub_counter']}"
                
                # sub_num = len(self.accounts[self.current_user]["subject_info"])
                # sub_id = f"subject_{sub_num}"
                
                
                sub_data = {
                    "teacher_name": teacher_name,
                    "subject_name": subject_name,
                    "subject_code": subject_code,
                    "section": subject_section,
                    "time_start": time_start,
                    "time_end": time_end,
                    "day1": day1,
                    "day2": day2,
                    "room": room,
                    "units": units,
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

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -    
         
    def check_task_due_date(self):
        
        tasks = self.accounts[self.current_user]['task']
        
        for task_data in tasks:
            task = tasks[task_data]
        
            # Convert to 24-hour format
            hour = int(task['hour'])
            if task['period'].upper() == 'PM' and hour != 12:
                hour += 12
            elif task['period'].upper() == 'AM' and hour == 12:
                hour = 0

            # Convert to datetime
            due_date_str = f"{task['day']} {task['month']} {task['year']} {hour}:{task['minutes']}"
            due_date = datetime.strptime(due_date_str, "%d %B %Y %H:%M")

            # Get current date and time
            now = datetime.now()

            # Compare
            if now > due_date and task['status'] == "incomplete":
                print("Beyond due date!")
                task['status'] = "missing"
            else:
                print("Still on time.")
        

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -    
    def handle_change_password(self, username, current_pass, new_pass, confirm_pass):
        if not username or not current_pass or not new_pass or not confirm_pass:
            return "Please fill in all fields!"

        # Look for user account
        user_found = None
        for acc_name in self.accounts:
            acc_data = self.accounts[acc_name]
            if acc_data["u_account"]["username"] == username:
                user_found = acc_data
                break

        if not user_found:
            return "Username not found!"

        # Check current password
        if user_found["u_account"]["password"] != current_pass:
            return "Incorrect current password!"

        # Confirm new password match
        if new_pass != confirm_pass:
            return "Passwords do not match!"

        # Check password length
        if len(new_pass) < 6:
            return "Password should be at least 6 characters!"

        # Update password
        user_found["u_account"]["password"] = new_pass
        print(f"Password updated for user: {username}")
        return "Password successfully changed!"
#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    def borrowed_method(self, action=None, title=None, count=1, status=None):
        if not self.current_user:
            return "No user logged in"

        user_data = self.accounts[self.current_user]
        if "borrowed_books" not in user_data:
            user_data["borrowed_books"] = []

        # Add or renew a borrowed book
        if action == "add" and title:
            # Check if the book already exists
            for book in user_data["borrowed_books"]:
                if book["title"] == title:
                    book["count"] += count  # Add count on renew
                    book["status"] = "not returned"  # Reset status if needed
                    return f"Book '{title}' renewed, total now {book['count']}."
            # If not found, create a new entry
            user_data["borrowed_books"].append({
                "title": title,
                "count": count,
                "status": "not returned"
            })
            return f"Book '{title}' added."

        # Update a borrowed book's status
        if action == "add" and title:
        # Check if the book already exists
            for book in user_data["borrowed_books"]:
                if book["title"] == title:
                    book["count"] += count  # Add count on renew
                    # Only reset status if the book is not returned
                    if book["status"] != "returned":
                        book["status"] = "not returned"
                    return f"Book '{title}' renewed, total now {book['count']}."

        # Get stats for dashboard
        elif action == "stats":
            books = user_data["borrowed_books"]
            total = sum(b["count"] for b in books)
            returned = sum(b["count"] for b in books if b["status"] == "returned")
            not_returned = total - returned
            return {"total": total, "returned": returned, "not_returned": not_returned}

    

        return None

    # ===========================
    # Borrowed books statistics
    # ===========================
    def get_borrowed_stats(self, username):
        """
        Returns total borrowed books, how many are returned, and not returned.
        """
        user = self.accounts.get(username)
        if not user:
            return {"borrowed": 0, "returned": 0, "not_returned": 0}

        borrowed_books = user.get("borrowed_books", [])

        borrowed = len(borrowed_books)
        returned = sum(1 for b in borrowed_books if b.get("status") == "returned")
        not_returned = borrowed - returned

        return {
            "borrowed": borrowed,
            "returned": returned,
            "not_returned": not_returned
        }

    def renew_book(self, title, count):
        # Check if book already exists in borrowed_books
        found = False
        for book in self.accounts[self.current_user]["borrowed_books"]:
            if book["title"] == title:
                # Add the renewed count to the existing count
                book["count"] += count
                found = True
                break

        if not found:
            # If not found, add it as a new book
            self.borrowed_method("add", title=title, count=count)
