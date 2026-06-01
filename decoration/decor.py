from login.adminastrator_login import Admin_Login

from login.Customer_login import login_to_customer
from login.manager_login import login_to_manager
from login.chef_login import login_to_chef




def main():
    print("\n" + "="*60)
    print("","",   "Welcome to Delicious Restaurant System"      )
    print( "           ---Kaula Lampur, Malaysia---", )
    print("="*60)
    print()
    print("-----------------   (Team '9')  ----------------")
    print("-------------Group Members and Roles------------")
    print()
    print("ID   Name                  Student_ID            Role")
    print()
    print("1.  Prativa Khanal        'NP070919'          - Administrator")
    print("2.  Chakra Khadka         'NP070901'          - Manager")
    print("3.  Suresh Dhami          'NP070940'          - Chef")
    print("4.  Sandeep Adhakari      'NP070887'          - Customer")
    print("_"*60)

    while True:
        print("\n+-+-+-+-Login Panel -+-+-+-+")
        print("-" * 60)
        print()
        print("1. Admin")
        print("2. Manager")
        print("3. Chef")
        print("4. Customer")
        print("5. Exit")
        print("_" * 60)

        choice = input("Enter Your Role from (1-5): ")

        if choice.isdigit() == False:
            print("Please enter a valid number from 1 to 5.\n")
            continue

        if choice == '1':
            print("\nRedirecting to Admin Login...\n")
            login_success = Admin_Login()  #Make Admin_Login return True or False
            if login_success == True:
                from admin_function.all_menu import admin_menu
                admin_menu()
            else:
                print("login Failed. Returning to login panel.\n ")

        elif choice == '2':
            print("\nRedirecting to Manager Login...\n")
            login_success = login_to_manager()  # Should return True/False
            if login_success:
                from manager_function.all_menu import manager_menu
                manager_menu()  # Assuming you have this
            else:
                print("Login Failed. Returning to login panel.\n")


        elif choice == '3':
            print("\nRedirecting to Chef Login...\n")
            login_success = login_to_chef()  # Should return True/False
            if login_success:
                from Chef_Function.all_menu import chef_menu
                chef_menu()
            else:
                print("Login Failed. Returning to login panel.\n")

        elif choice == '4':
            print("\nRedirecting to Customer Login...\n")
            login_success = login_to_customer()  # Should return True/False
            if login_success:
                from Customer_Function.all_menu import customer_menu
                customer_menu()
            else:
                print("Login Failed. Returning to login panel.\n")


        elif choice == '5':
            print("\nExiting... Thank you for using Delicious Restaurant System!\n!")
            break
        else:
            print("Invalid choice. Please select between 1 and 5.\n")
