username = input("Please enter your username: ")

len = len(username)

if len > 12:
    print("Your username can not contain more than 12 characters!")
elif username.find(" ") > 1:
    print("Your username cannot contain spaces!")
elif not username.isalpha():
    print("Your username cannot contain numbers!")
else:
    print(f"{username} welcome to the system!")