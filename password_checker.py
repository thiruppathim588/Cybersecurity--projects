password = input("Enter sample password: ")

if len(password) < 8:
    print("Weak Password")
elif password.isalnum():
    print("Add special characters")
else:
    print("Good Password")
