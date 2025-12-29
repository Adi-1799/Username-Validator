# validate User Name input exercise
# 1. Username is no more than 12 characters
# 2. Username must not contain spaces
# 3. Username must not contain digits

username = input("Please enter your username: ")

if len(username) > 12:
    print("User Name cannot be longer than 12 characters")
elif not username.find(" ") == -1:
    print("User Name cannot contain spaces")
elif not username.isalpha():
    print("User Name can contain only letters")
else:
    print(f"Welcome {username}")