#pw must be more than 8 char
#pw must have upper and lower case letters
#Pw must have at least one number
#Pw must have at least one special character

import re

def validate_password(pw):
    if len(pw) < 8:
        return "insufficient length"
    
    if not any(char.isdigit() for char in pw):
        return "insert digit"
    
    if not any(char.isupper() for char in pw):
        return "insert uppercase letter"
    
    if not any(char.islower() for char in pw):
        return "insert lowercase letter"
    
    if not re.search(r'[!@#$%^&*()-+]', pw):
        return "insert special character"
    
    return "strong password"

def password_checker():
    while True:
        password = input("Enter your password and type 'exit' to quit: ")
    
        if password.lower() == "exit":
            print("Exiting password checker.")
            break

        result = validate_password(password)
        print(result)

if __name__ == "__main__":
    password_checker()