def check_case(char):
    if char.isupper():
        return f"'{char}' is an uppercase letter."
    elif char.islower():
        return f"'{char}' is a lowercase letter."
    else:
        return f"'{char}' is not a valid letter."

user_input = input("Enter a character: ")

# make sure exactly one character is given
if len(user_input) == 1:
    print(check_case(user_input))
else:
    print("Error: Please enter exactly one character.")