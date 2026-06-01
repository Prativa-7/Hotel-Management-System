from update_profiles.chef_update_profile import update_chef
from Chef_Function.orders import view_orders
from Chef_Function.orders import update_order_status
from Chef_Function.ingredients import ingredient_menu



def chef_menu():
        while True:
            print("\n========================== Chef Menu =============================")
            print("1. Update Profile")
            print("2. View Orders")
            print("3. Update Order Status")
            print("4. Manage Ingredients")
            print("5. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                update_chef()
            elif choice == "2":
                view_orders()
            elif choice == "3":
                update_order_status()
            elif choice == "4":
                ingredient_menu()
            elif choice == "5":
                print("thank you for using our website !")
                break
            else:
                print("Invalid choice. Please enter a valid choice(1-5).")
#chef_menu()


