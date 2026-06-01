import os
def login_to_customer():
    if os.path.exists("customer_profile.txt"):
        print("customer_profile.txt exits")
    else:
        print("File not found")
        with open("customer_profile.txt", "w") as f:
            f.write("customer,customer#12")
        print("Created customer_profile.txt with default credentials.")

    with open("customer_profile.txt", "r") as f:
        line = f.readline().strip()
        if "," in line:
            correct_username, correct_password = line.split(",")
        else:
            print("Invalid admin profile format!!")
            return

    attempts = 3


    while attempts>0:
        username = input("Enter Username: ")
        password = input("Enter Password: ")

        if username == correct_username and password == correct_password:
            print("\nLogin Successful!\n")
            print("_" * 80)
            return True
        else:
          attempts = attempts - 1
          print(f"Invalid Credentials! Attempts remaining:{attempts}")

    print("\nAccess Denied! Too many failed attempts.")
    return False
#login_to_customer()