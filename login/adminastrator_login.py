import os
from admin_function.all_menu import admin_menu
# from login.view_s import view_sales
def Admin_Login():
    if os.path.exists("admin_profile.txt"):
        print("admin_profile.txt exits")
    else:
        print("File not found")
        with open("admin_profile.txt", "w") as f:
            f.write("admin,admin#12")
        print("Created admin_profile.txt with default credentials.")

    with open("admin_profile.txt", "r") as f:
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

