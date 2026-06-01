
from admin_function.add_edit_delete import manage_staff
from admin_function.view_feedback import view_customer_feedback
from update_profiles.admin_update_profile import update_Administrator_profile
from admin_function.view_sales import view_sales_report
from admin_function.view_feedback import view_customer_feedback


def admin_menu():
    while True:
        print("\n" + "="*60)
        print("Welcome to Admin Panel")
        print("-"*60)
        print("\t1. Manage staff - Manager, Chef (Add, Edit, Delete)")
        print("\t2. View sales report based on month, chef etc.")
        print("\t3. View feedback sent by customers.")
        print("\t4. Update own profile.")
        print("\t5. Logout")
        print("-" * 60)

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            print("-"*60)
            print("\nYou selected: Manage staff")
            manage_staff()
        elif choice == '2':
            print("-"*60)
            view_sales_report()
        elif choice == '3':
            print("-"*60)
            print("\nYou selected: View feedback")

            view_customer_feedback()
        elif choice == '4':
            print("-"*60)
            print("\nYou selected: Update profile")
            update_Administrator_profile()
        elif choice == '5':
            print("-"*60)
            print("\nLogging out from Admin Menu...\n")
            return
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")
#admin_menu()