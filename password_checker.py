import string
def check_password_strength(password):
    has_min_length =len(password) >=8
    has_upper = any(char.isupper() for char in password) 
    has_lower =any(char.islower()for char in password)
    has_digit=any(char.isdigit()for char in password)
    has_special=any(char in string.punctuation for char in password)
    return all([has_min_length,has_upper,has_lower,has_digit,has_special])

#Script that asks user for password
if __name__== "__main__":
    password = input("Enter your password")
    if check_password_strength(password):
        print("Your password is strong")
    else:
        print("weak password.Make sure it has:")
        print("- At least 8 characters")
        print("- Uppercase letter and lower letter")
        print("- At least one digit(0-9)")
        print("- At least one character(!,@,#,$,%, etc.)")



