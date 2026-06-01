import os

def add_staff():
        while True:
            print("\n" + "=" * 60)
            print("         ADD NEW STAFF - Manager / Chef")
            print("=" * 60)

            # Input full name and validate  name  (should have only first and last name, both alphabetic)
            full_name = input("Enter your Full Name: ").strip()
            name = full_name.split()

            # checking full name conatin fname and lname)
            if len(name) < 2:
                print("Full Name must contain First and Last name")
                continue
            elif len(name) > 2:
                print("Enter only First and Last name")
                continue
            else:
                fname, lname = name

                # Validate first name contains only alphabets
                for ch in fname:
                    if not ch.isalpha():
                        print("Error: First name must only contain alphabets.\n")
                        break
                else:
                    # Validate last name contains only alphabets
                    for ch in lname:
                        if not ch.isalpha():
                            print("Error: Last name must only contain alphabets.\n")
                            break
                    else:
                        # If both names are valid, exit name loop
                        break

        # Checking for Role
        while True:

            role = input("Enter role (Manager/Chef): ").strip()
            if role.lower() in ["manager", "chef"]:
                break
            else:
                print("Error: Invalid role. Role must be 'Manager' or 'Chef'.\n")

        # checking for Age contain Digit
        while True:
            age = input("Enter age: ").strip()
            all_digit = True
            for ch in age:
                if ch.isdigit():
                    pass
                else:
                    all_digit = False
                    break
            if all_digit:
                break
            else:
                print("Age olny contain Number!Try Again")

        ## checking For salary
        while True:
                salary = input("Enter Monthly Salary: ").strip()
                if salary.isdigit():
                    break
                else:
                    print("Error: Salary must contain only numbers.\n")

        # combine first and last name
        name = fname + " " + lname

        # checking for Password validationn
        while True:
            pwd = input("Enter staff password: ")

            has_alphabate = False
            has_digit = False
            has_special_characters = False
            special_characters = "!@#$%^&*()_+-=,./<>?;:'\"[]{}|\\~"

            for char in pwd:
                if char.isalpha():
                    has_alphabate = True
                elif char.isdigit():
                    has_digit = True
                else:
                    for sp in special_characters:
                        if char == sp:
                            has_special_characters = True
                            break
            if has_alphabate and has_digit and has_special_characters == True:
                break
            else:
                print("Invalid password! Password must contain Alphabet, number and special character")
                continue

        with open("staff.txt", "a") as file:
            file.write(f"{name},{role},{age},{salary},{pwd}\n")
            print(f"staff '{name}' Added Successfully")
            print("-" * 60)

#add_staff()




def edit_staff():

    print("\n" + "=" * 60)
    print("     EDIT STAFF - Manager / Chef")
    print("\n"+ "=" * 60)


    with open("staff.txt", "r") as file:
        lines = file.readlines()

    if len(lines) == 0:
        print("There is No staff record to edit.")
        return


    print("\nStaff List:")
    for line in lines:
        data = line.strip().split(",")
        print(f"- {data[0]} - ({data[1]})")

    name_to_edit = input("Enter the full name of the staff to edit: ").strip()
    found = False
    new_lines = []

    for line in lines:
        data = line.strip().split(",")
        if data[0] == name_to_edit:
            found = True
            print("\nEditing details for:", data[0])
            print()

            # Edit Role

            while True:
                New_Role = input("Enter new role (Manager/chef): ").strip()
                if New_Role.lower() in ["manager", "chef"]:
                    break
                else:
                    print("Invalide role. Role must be (Manager or Chef). Try again")

                print()
            #Edit Age
            while True:
                New_Age = input("Enter New age: ").strip()
                if New_Age.isdigit():
                    break
                else:
                    print("Age olny contain Number!Try Again")
                print()

            # Edit Salary
            while True:
                New_Salary = input("Enter new salary: ").strip()
                if New_Salary.isdigit():
                    break

                else:
                        print("Salary must contain Numbers Try Again")
                print()


            #Applying  Validation for Password( contain Alphabate, Digit, special character)
            while True:
                New_pwd = input("Enter new password: ").strip()
                has_alphabate = False
                has_digit = False
                has_special_characters = False
                special_characters = "!@#$%^&*()_+-=,./<>?;:'\"[]{}|\\~"

                for char in New_pwd:
                    if char.isalpha():
                        has_alphabate = True
                    elif char.isdigit():
                        has_digit = True
                    else:
                        for sp in special_characters:
                            if char == sp:
                                has_special_characters = True
                                break
                if has_alphabate and has_digit and has_special_characters == True:
                    break
                else:
                    print("Invalid password! Password must contain Alphabet, number and special character")
                    continue

            update_line = f"{data[0]},{New_Role},{New_Age},{New_Salary},{New_pwd}\n"
            new_lines.append(update_line)
        else:
            new_lines.append(line)

    print()
    if found:
        with open("staff.txt","w") as file:
            for line in new_lines:
                file.write(line)
        print(f"\nStaff '{name_to_edit}' Edited Successfully.")
    else:
        print(f"No staff found with the name '{name_to_edit}'.")
    print("-"*60)

#edit_staff()




def delete_staff():
    print('-'*60)

    if os.path.exists("staff.txt") == False:
        print("No staff file found.")
        return
    with open("staff.txt","r") as file:
        lines = file.readlines()

    if len(lines) == 0:
        print("There is No staff record to delete.")
        return
    print("\nStaff List:")
    for line in lines:
        data = line.strip().split(",")
        print(f"- {data[0]} - ({data[1]})")

    # ask for name to delete

    while True:
        name_to_delete = input("Enter the full name of the staff to delete: ").strip()
        if len(name_to_delete.split()) == 2:
            break
        else:
            print("Please enter a valid name (fname and lname)")
    new_lines = []
    deleted = False

    for line in lines:
        staff_name = line.strip().split(",")[0]
        if staff_name.lower() == name_to_delete.lower():
            deleted = True
            continue
        else:
            new_lines.append(line)

    if deleted:
        with open("staff.txt","w") as file:
            file.writelines(new_lines)
        print(f"\nStaff '{name_to_delete}' Deleted Successfully!.")
    else:
        print(f"No staff found with the name '{name_to_delete}'.")
    print("-"*60)
#delete_staff()


def manage_staff():
    print('-'*60)
    while True:
        print("\n---Manage Staff Menu---")
        print("1. Add Staff")
        print("2. Edit Staff")
        print("3. Delete Staff")
        print("4. Exit...")

        choice = input("Enter your choice(1-4): ")

        if choice == '1':
            add_staff()
            print("Redirecting to the Adding Staff")
        elif choice == '2':
            edit_staff()
            print("Redirecting to the Editing Staff")
        elif choice == '3':
            delete_staff()
            print("Redirecting to the Deleting Staff")
        elif choice == '4':
            print("Returning to Admin Menu...")
            break
        else:
            print("Invalid Choice! PLZ enter 1 to 4.")
            continue
#manage_staff()