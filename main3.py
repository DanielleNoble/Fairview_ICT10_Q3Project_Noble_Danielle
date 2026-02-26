from pyscript import display, document


def validate_account(e):
   document.getElementById("message").innerHTML = ""


   # password = document.getElementById("password").value
   # has_letter = any(char.isalpha() for char in password)
   # has_number = any(char.isdigit() for char in password)
   # is_long_enough = len(password) >= 10


   # if not (has_letter and has_number and is_long_enough):
   #     error_msg = "Password must: "
   #     if not is_long_enough:
   #         error_msg += "be at least 10 characters long, "
   #     if not has_letter:
   #         error_msg += "contain at least one letter, "
   #     if not has_number:
   #         error_msg += "contain at least one number, "
   #         display(error_msg[:-2] + ".", target="message")
   #     return


   # display("Account created successfully!", target="message")


   password = document.getElementById("password").value
   username = document.getElementById("username").value


   if len(username) <= 7: #This code checks the no. of characters in the username
       display(f"Username must be at least 7 characters long.", target="message")
       return
   if len(password) <= 10: #This code checks the no. of characters in the password
       display(f"Password must be at least 10 characters long.", target="message")
       return
   if not any(c.isalpha() for c in password):
       display(f"Password must contain at least one letter.", target="message")
       return
   if not any(c.isdigit() for c in password):
       display(f"Password must contain at least one number.", target="message")
       return


   display("Account created successfully!", target="message")
