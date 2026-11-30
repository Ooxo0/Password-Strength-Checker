# checks if password is more than or equal to 8 characters
def passlen_checker(user_password):
    return len(user_password) >= 8
# uhh checks how many of each character type is in the password and incriment the variable +1 per type of that character in that password
def char_types(user_password):
    upper_p = 0
    lower_p = 0
    digits_p = 0
    special_char_p = 0

    for char in user_password:
        if char.isupper():
            upper_p += 1
        elif char.islower():
            lower_p += 1
        elif char.isdigit():
            digits_p += 1
        else:
            special_char_p += 1

    return upper_p, lower_p, digits_p, special_char_p

def is_common(user_password):
    common_p = ["Password123","abc123","querty","123456", "password123"]
    return user_password.lower() in common_p


user_password = input("Enter your password: ")
while passlen_checker(user_password) == False or is_common(user_password) == True:
    if passlen_checker(user_password)  == False:
        print("Password needs to 8 characters or more")
    else:
        print("Password too common")
    user_password = input("Enter your password again: ")
print("Password Accepted")

def password_security_score(user_password):
    upper, lower, digits, special = char_types(user_password)
    points = 0
    if upper > 0:
        points += 1
    if lower >0:
        points += 1
    if digits > 0:
        points +=1
    if special > 0:
        points +=1
    if len(user_password) >=12:
        points +=1
    return points
        

if password_security_score(user_password) <= 2:
    print("Weak password")
elif password_security_score(user_password) <= 4:
        print("Medium password")
else:
        print("Strong password, Well done!")

        





