from Customer_Function.send_feedback import send_feedback_to_admin
from Customer_Function.view_orders_add_edit_delete import food_menu
from Customer_Function.view_status import view_order_status
from update_profiles.customer_update_profile import update_customer


def customer_menu():
    while True:
        print("\n--- Customer Menu ---")
        print("1. View & Order Food")
        print("2. View Order Status")
        print("3. Send Feedback to Admin")
        print("4. Update Profile")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == '1':
            food_menu()
        elif choice == '2':
            view_order_status()
        elif choice == '3':
            send_feedback_to_admin()
        elif choice == '4':
            update_customer()
        elif choice == '5':
            print("logout from Customer Menu...")
            return
        else:
            print("Invalid choice. Please enter 1 to 5.")
customer_menu()