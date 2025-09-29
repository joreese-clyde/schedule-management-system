class UserAccount:
    def __init__(self):
        self.accounts = {}
        self.current_user = None

    def register(self, username, password):
        if len(password) < 6:
            return "Password should be at least 6 characters"

        if username in self.accounts:
            return "User already exists"
        else:
            user_id = len(self.accounts) + 1
            self.accounts[username] = {
                "user_id": user_id,
                "username": username,
                "password": password,
                "gmail": None,
                "personal_info": [],
                "schedule": [],
                "to_do_list": [],
                "plan": []
            }
            #check 
            print(self.accounts)
            return "Registration successful"

    def login(self, username, password):
        if username in self.accounts and self.accounts[username]["password"] == password:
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
            if acc_data["username"] == username: 
                user_found = acc_data
                break

        if not user_found:
            return "Username not found!"

        if new_pass != confirm_pass:
            return "Passwords do not match!"

        if len(new_pass) < 6:
            return "Password should be at least 6 characters!"

        user_found["password"] = new_pass
        print(f"Password updated for user: {username}") 
        return "Password successfully updated!"
    
    def logout(self):
        self.current_user = None
        return "Logged out!"
    

