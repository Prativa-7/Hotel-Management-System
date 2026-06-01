import os

# View all ingredients
file_name = "ingredients.txt"
def view_ingredients():
    print("\n======================= View Ingredients ================================")

    if not os.path.exists(file_name):
        print("No ingredients file found.")
        return

    file = open(file_name, "r")
    lines = file.readlines()
    file.close()

    if len(lines) == 0:
        print("No ingredients found.")
        return

    for line in lines:
        line = line.strip()
        if line != "":
            parts = line.split("|")
            if len(parts) == 3:
                print(f"ID: {parts[0]} | Name: {parts[1]} | Quantity: {parts[2]}")
            else:
                print("Skipped a bad line:", line)
#view_ingredients()

# Add a new ingredient
def add_ingredient():
    print("\n======================= Add Ingredient ================================")
    name = input("Enter ingredient name: ")
    quantity = input("Enter quantity: ")

    # Read existing lines
    file = open("ingredients.txt", "r")
    lines = file.readlines()
    file.close()

    new_id = 1
    if len(lines) > 0:
        last_line = lines[-1].strip().split("|")
        if len(last_line) == 3 and last_line[0].isdigit():
            new_id = int(last_line[0]) + 1

    new_line = f"{new_id}|{name}|{quantity}\n"
    file = open(file_name, "a")
    file.write(new_line)
    file.close()
    print("Ingredient added successfully.")


#add_ingredient()

# Edit existing ingredient
def edit_ingredient():
    print("\n======================= Edit Ingredient ================================")
    view_ingredients()
    edit_id = input("Enter ingredient ID to edit: ")

    file = open("ingredients.txt", "r")
    lines = file.readlines()
    file.close()

    found = False
    new_lines = []

    for line in lines:
        line = line.strip()
        parts = line.split("|")
        if len(parts) == 3:
            if parts[0] == edit_id:
                found = True
                new_name = input("Enter new name: ")
                new_quantity = input("Enter new quantity: ")
                new_line = f"{parts[0]}|{new_name}|{new_quantity}\n"
                new_lines.append(new_line)
            else:
                new_lines.append(line + "\n")
        else:
            new_lines.append(line + "\n")

    if found:
        file = open(file_name, "w")
        file.writelines(new_lines)
        file.close()
        print("Ingredient updated successfully.")
    else:
        print("Ingredient ID not found.")

# Delete an ingredient
def delete_ingredient():
    print("\n======================= Delete Ingredient ================================")
    view_ingredients()
    delete_id = input("Enter ingredient ID to delete: ")

    file = open("ingredients.txt", "r")
    lines = file.readlines()
    file.close()

    found = False
    new_lines = []

    for line in lines:
        line = line.strip()
        parts = line.split("|")
        if len(parts) == 3:
            if parts[0] == delete_id:
                found = True
                continue  # skip this line
            else:
                new_lines.append(line + "\n")
        else:
            new_lines.append(line + "\n")

    if found:
        file = open(file_name, "w")
        file.writelines(new_lines)
        file.close()
        print("Ingredient deleted successfully.")
    else:
        print("Ingredient ID not found.")

# Main menu for ingredients
def ingredient_menu():
    while True:
        print("\n======================= Ingredient Menu ================================")
        print("1. View Ingredients")
        print("2. Add Ingredient")
        print("3. Edit Ingredient")
        print("4. Delete Ingredient")
        print("5. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            view_ingredients()
        elif choice == "2":
            add_ingredient()
        elif choice == "3":
            edit_ingredient()
        elif choice == "4":
            delete_ingredient()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please enter a number between (1-5)")
#ingredient_menu()