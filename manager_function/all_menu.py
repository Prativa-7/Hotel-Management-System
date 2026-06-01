from manager_function.manage_food_menu import menu
from manager_function.manage_customer import manage_customer_a_e_d
from manager_function.view_ingredients import view_food_ingredients
from update_profiles.manager_update_profile import update_manager




def manager_menu():
    while True:
        print("\n=== Manager Menu ===")
        print("1. Manage Customers")
        print("2. Manage Menu Categories and Pricing")
        print("3. View Ingredients List Requested by Chef")
        print("4. Update Own Profile")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            manage_customer_a_e_d()

        elif choice == "2":
            menu()

        elif choice == "3":
            view_food_ingredients()

        elif choice == "4":
            update_manager()

        elif choice == "5":
            print("Exiting Manager Menu. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


