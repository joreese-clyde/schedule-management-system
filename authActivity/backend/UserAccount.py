class UserAccount:
    def __init__(self):
        self.accounts = {
    # 'John': {
    #     'user_id': 1, 
    #     'username': 'John', 
    #     'password': 'asdasd', 
    #     'gmail': None,
    #     'personal_info': []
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
                "user_id": user_id,
                "username": username,
                "password": password,
                "gmail": None,
                "personal_info": [],
            }
            #check input
            print(self.accounts)
            return "Registration successful"

    def login(self, username, password):
        if username in self.accounts and self.accounts[username]["password"] == password:
            self.current_user = username
            #check input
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

    def manage_post(self, post):
        if post == "":
            return "You have not entered yet!"
        else:
            post_id = len(self.accounts[self.current_user]["post"])
            self.accounts[self.current_user]["post"].append({"post_id": post_id,"post": post, "likes": 0, "liked_users": [] , "comments": []})
            #check input
            print(self.accounts)
            return "Posted!"
        
    def manage_comment(self, user, comment, post_id):
        new_comment = {"who_comment": self.current_user, "user_comment": comment}
        
        #check input
        print(user, comment, post_id)   
           
        self.accounts[user]["post"][post_id]["comments"].append(new_comment)
        return "Commented!"
    
    def manage_likes(self, user, post, btn_ref):
        """Backend logic for like/unlike toggle"""
        post.setdefault("liked_users", [])

        if self.current_user not in post["liked_users"]:
            # Like the post
            post["likes"] += 1
            post["liked_users"].append(self.current_user)
            if btn_ref:
                btn_ref.configure(fg_color="#ff0000")  # Red for liked
                btn_ref.configure(text=f"{post['likes']}")
            return "You liked a post!"
        else:
            # Unlike the post
            post["likes"] -= 1
            post["liked_users"].remove(self.current_user)
            if btn_ref:
                btn_ref.configure(fg_color="#e6e6e6")  # Revert color
                btn_ref.configure(text=f"{post['likes']}")
            return "You unliked a post!"