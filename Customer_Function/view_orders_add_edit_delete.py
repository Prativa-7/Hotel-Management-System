
import os


file_name = "food_items_menu.txt"

def view_food():
    print()
    print("_"*50)
    print("\n-""-+-+-+-+-view Food Items-+-+-+-+-+-")
    print("-"*50)
    with open(file_name, "r") as f:
        lines = f.readlines()
        if not lines:
            print("Menu is Empty.")
        else:
            for line in lines:
                print(line.strip())

#view_food()

def order_food():
    view_food()
    print()
    print("-" * 30)



    while True:
        #view_food()
        print("=" * 50)
        print("\n----Order Food Menu ----")

        order_name = input("Enter the food name to order: ").strip().lower()
        print()

        found = False
        with open(file_name, "r") as f:
            for line in f:
                if order_name in line.lower():
                    with open("Customer_order.txt", "a") as order_file:
                        order_file.write(line)
                    print("-" * 50)
                    print(f"Your order for '{order_name}' has been placed.")
                    found = True
                    break

        if not found:
            print("Item not found in menu.")

        print("-" * 50)
        more = input("Do you want to order more? (yes/no): ").strip().lower()
        if more != "yes":
            break

#order_food()



def add_food():
    print("\n" + "=" * 60)
    view_food()
    print("         Add Food Items to Your Order")
    print("=" * 60)

    while True:
        #  Step 1: Show menu items
        if not os.path.exists("Customer_order.txt"):
            print(" Menu file not found!")
            return

        print("\n Available Menu:")
        print("-" * 60)
        with open("Customer_order.txt", "r") as menu_file:
            menu_lines = menu_file.readlines()
            for line in menu_lines:
                print(line.strip())
        print("-" * 60)

        #  Step 2: Ask user to input food name
        food_name = input("Enter food name exactly as shown in the menu: ").strip().lower()
        food_found = False

        for item in menu_lines:
            line = item.strip()
            parts = line.split(".", 1)  # Split at first dot to ignore numbering

            if len(parts) == 2:
                food_part = parts[1]  # e.g., "Chicken Burger - 100"
                food_info = food_part.split(" - ")

                if len(food_info) == 2:
                    menu_food_name = food_info[0].strip().lower()

                    if food_name == menu_food_name:
                        #  Food found, write to customer order
                        with open("Customer_order.txt", "a") as customer_file:
                            customer_file.write(line + "\n")
                        print("\nFood item added to your order.")
                        food_found = True
                        break

        if not food_found:
            print("\n Food not found in menu. Please select only from the displayed menu.")

        print("-" * 60)
        more = input(" Do you want to add more food? (yes/no): ").strip().lower()
        if more != "yes":
            print("\n Done adding food to your order.\n")
            break



#add_food()


def edit_food():
        print("="*50)
        print("\n----Edit Food Order----")
        if not os.path.exists("Customer_order.txt"):
            return

        with open("Customer_order.txt", "r") as f:
            orders = f.readlines()

        if not orders:
            print("No orders found.")
            return


        while True:

            # Show current orders
            print("\n(--------Current Orders--------):")
            for i in range(len(orders)):
                print(f"{i + 1}. {orders[i].strip()}")
                print()
                print("-"*50)

            order_no = input("Enter the order number you want to edit(or type 'exit' to cancle): ").strip()
            if order_no == "exit":
                print("Exit canceled.")
                print("-"*50)
                print()
                return

            if not order_no.isdigit():
                print("Invalid input. Please enter a number.")
                continue

            order_index = int(order_no) - 1

            if order_index < 0 or order_index >= len(orders):
                print("Invalid order number.")
                continue

            break
        if not os.path.exists(file_name):
            print("Menu file not found.")
            return

        with open(file_name, "r") as menu_file:
            menu_items = menu_file.readlines()

        while True:
            print("\n---- Available Food Menu ----")
            for item in menu_items:
                print(item.strip())
                print("-"*60)
            new_food_no = input("Enter the food number from menu to replace with (or type 'exit' to cancel): ").strip()
            print()

            if new_food_no.lower() == "exit":
                print("Edit cancelled.")
                print()
                return
            if not new_food_no.isdigit():
                print("Invalid input. Please enter a number.")
                continue

            found = False
            for item in menu_items:
                if item.startswith(new_food_no + "."):
                    orders[order_index] = item
                    found = True
                    break

            if not found:
                print("Food number not found in menu.")
                continue

            # Replacement found, break loop
            break

            # Save changes
        with open("Customer_order.txt", "w") as f:
            f.writelines(orders)
        print("Order updated successfully.")
    #edit_food()

#edit_food()

def delete_food():
        print("=" * 50)
        print("\n---------Delete Customer Order-------")

        if not os.path.exists("Customer_order.txt"):
            print("No orders found.")
            return

        with open("Customer_order.txt", "r") as f:
            orders = f.readlines()

        if not orders:
            print("Customer order list is empty.")
            return

        # Show current orders
        print("\nYour Current Orders:")
        for i, order in enumerate(orders, 1):
            print(f"{i}. {order.strip()}")

        while True:
            order_no = input("Enter the order number you want to delete (or type 'exit' to cancel): ").strip()
            if order_no.lower() == "exit":
                print("Deletion canceled.")
                return

            if not order_no.isdigit():
                print("Please enter a valid number.")
                continue

            index = int(order_no) - 1

            if index < 0 or index >= len(orders):
                print("Invalid order number.")
                continue

            # Delete the selected order
            deleted_order = orders.pop(index)

            with open("Customer_order.txt", "w") as f:
                f.writelines(orders)

            print("-" * 50)
            print(f"Deleted order: {deleted_order.strip()}")
            print("Order deleted successfully.")
            print("-" * 50)
            break

#delete_food()




#pay_to_confirm()

def pay_to_confirm():
    print("\n" + "=" * 60)
    print("          Pay To Confirm Your Food Orders ")
    print("=" * 60)

    if not os.path.exists("Customer_order.txt"):
        print("  No orders found. You have not ordered anything yet.")
        return

    with open("Customer_order.txt", "r") as f:
        orders = f.readlines()

    if len(orders) == 0:
        print(" Your order list is empty.")
        return

    print("\n  Your Current Orders:")
    print("-" * 60)

    total = 0
    valid_orders = []

    for order in orders:
        line = order.strip()
        print(line)
        parts = line.split(" - ")

        if len(parts) == 2:
            price_str = parts[1].replace("RM", "").strip()

            # Manual float validation
            dot_count = price_str.count(".")
            if dot_count <= 1 and all(c.isdigit() or c == '.' for c in price_str if price_str):
                if price_str.replace(".", "", 1).isdigit():
                    price = float(price_str)
                    total += price
                    valid_orders.append(line)
                    continue

        print(f" Invalid format or price in line: {line}")

    if len(valid_orders) == 0:
        print("\n No valid items to pay for.")
        return

    print("-" * 60)
    print(f" Total Amount to Pay: RM {total:.2f}")
    print("-" * 60)

    while True:
        confirm = input(" Type 'yes' to confirm payment or 'no' to cancel: ").strip().lower()
        if confirm == "yes":
            os.remove("Customer_order.txt")
            print("\n  Payment Confirmed! Thank you for your order.")
            print(" Order list cleared.")
            break
        elif confirm == "no":
            print("\n  Payment not confirmed. Your order is still saved.")
            break
        else:
            print("Invalid input! Please type 'yes' or 'no'.")


# pay_to_confirm()



def food_menu():
    while True:
        print("_"*60)
        print("\n-------------Welcome to Food Menu----------")
        print("=" * 60)
        print("\n +-+-+-+-+-+-+--Customer Food Order menu--+-+-+-+-+-")
        print("="*50)
        print("        1. View Food")
        print("        2. Order Food")
        print("        3. Add Food")
        print("        4. Edit Food")
        print("        5. Delete Food")
        print("        6. Pay To Confirm Food")
        print("        7. Exit customer menu")
        print("_" * 60)
        choice =       input("Enter your choice(1-7): ").strip()


        if choice == "1":
            view_food()
        elif choice == "2":
            order_food()
        elif choice == "3":
            add_food()
        elif choice == "4":
            edit_food()
        elif choice == "5":
            delete_food()
        elif choice == "6":
            pay_to_confirm()
        elif choice == "7":
            print("Exiting customer menu.")
            break
        else:
            print("Invalid choice. Please enter 1 to 7.")

#food_menu(













