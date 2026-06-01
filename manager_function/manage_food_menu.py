import os

file_name = "food_items_menu.txt"

food_items = [
    "1. Chicken Burger - 100",
    "2. Veg Pizza - 90",
    "3. Fried Rice - 60",
    "4. Mo:Mo - 80",
    "5. Sprite - 50",
    "6. Nodless - 60",
    "7. Coffee - 30"
]

def initialize_menu():
    if not os.path.exists(file_name):
        with open(file_name, "w") as f:
            for item in food_items:
                f.write(item + "\n")


# View food_menu_items

def view_food():
    print("\n" + "-" * 50)
    print("            View Food Items")
    print("-" * 50)

    if not os.path.exists(file_name):
        print("Menu file not found.")
        return

    with open(file_name, "r") as f:
        lines = f.readlines()

    if len(lines) == 0:
        print("Menu is empty.")
        return

    for line in lines:
        print(line.strip())


# add food here
def add_food():
    print("\n" + "-" * 50)
    print("            Add New Food Item")
    print("-" * 50)

    with open(file_name, "r") as f:
        lines = f.readlines()

    current_number = len(lines) + 1

    while True:
        name = input("Enter food name: ").strip()
        if name.replace(" ", "").isalpha():
            break
        else:
            print("Food name must contain only alphabets.")

    while True:
        price = input("Enter food price (e.g., 100): ").strip()
        if price.isdigit():
            break
        else:
            print("Invalid price. Only numbers are allowed.")

    new_item = f"{current_number}. {name} - {price}\n"

    with open(file_name, "a") as f:
        f.write(new_item)

    print("Food item added successfully.")



# Edit Food_menu items

def edit_food():
    print("\n" + "-" * 50)
    print("            Edit Food Item")
    print("-" * 50)

    with open(file_name, "r") as f:
        lines = f.readlines()

    if len(lines) == 0:
        print("Menu is empty.")
        return

    for line in lines:
        print(line.strip())

    while True:
        number = input("Enter the item number to edit: ").strip()
        if number.isdigit():
            break
        else:
            print("Invalid input. Enter a valid number.")

    index = int(number) - 1

    if index < 0 or index >= len(lines):
        print("Item number not found.")
        return

    while True:
        new_name = input("Enter new food name: ").strip()
        if new_name.replace(" ", "").isalpha():
            break
        else:
            print("Name must contain only alphabets.")

    while True:
        new_price = input("Enter new food price: ").strip()
        if new_price.isdigit():
            break
        else:
            print("Invalid price.")

    lines[index] = f"{number}. {new_name} - {new_price}\n"

    with open(file_name, "w") as f:
        f.writelines(lines)

    print("Food item edited successfully.")



# Delete Food menu items

def delete_food():
    print("\n" + "-" * 50)
    print("            Delete Food Item")
    print("-" * 50)

    with open(file_name, "r") as f:
        lines = f.readlines()

    if len(lines) == 0:
        print("Menu is empty.")
        return

    for line in lines:
        print(line.strip())

    while True:
        number = input("Enter the item number to delete: ").strip()
        if number.isdigit():
            break
        else:
            print("Invalid input.")

    index = int(number) - 1

    if index < 0 or index >= len(lines):
        print("Item not found.")
        return

    del lines[index]

    # Re-number the list
    updated_lines = []
    count = 1
    for line in lines:
        parts = line.strip().split(" - ")
        if len(parts) == 2:
            name = parts[0].split(". ", 1)[-1]
            price = parts[1]
            updated_lines.append(f"{count}. {name} - {price}\n")
            count += 1

    with open(file_name, "w") as f:
        f.writelines(updated_lines)

    print("Food item deleted successfully.")



def menu():
    while True:
        print("\n" + "=" * 60)
        print("     Customer Food Menu Management")
        print("=" * 60)
        print("1. View Food")
        print("2. Add Food")
        print("3. Edit Food")
        print("4. Delete Food")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            view_food()
            print("Food Menu Viewed.")
        elif choice == "2":
            add_food()
            print(" food item adding.")
        elif choice == "3":
            edit_food()
            print(" food item editing.")
        elif choice == "4":
            delete_food()
            print(" food item deletion.")
        elif choice == "5":
            print("Exiting menu. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

#menu()
