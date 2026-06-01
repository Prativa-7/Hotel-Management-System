import os

def add_customer():
    print("\n" + "=" * 60)
    print("     ADD CUSTOMER")
    print("=" * 60)

    while True:
        Customer_name = input("Enter Customer Name: ").strip()
        if Customer_name.replace(" ", "").isalpha():
            break
        else:
            print("Invalid customer name! Name should only contain alphabets.")

    while True:
        customer_address = input("Enter Customer Address (only province): ").strip()
        if customer_address.replace(" ", "").isalpha():
            break
        else:
            print("Invalid address! Only alphabets are allowed.")

    while True:
        Email = input("Enter Customer Email ID (abc1@gmail.com): ").strip()
        has_Alpha = False
        has_Numeric = False
        has_At = False
        ends_with_gmail = Email.endswith("gmail.com")

        for ch in Email:
            if ch.isalpha():
                has_Alpha = True
            elif ch.isdigit():
                has_Numeric = True
            elif ch == "@":
                has_At = True

        if has_Alpha and has_Numeric and has_At and ends_with_gmail:
            break
        else:
            print("Invalid Email! It must contain letters, digits, '@', and end with 'gmail.com'.")

    while True:
        phone_number = input("Enter Customer Phone Number(10 digit): ").strip()
        if phone_number.isdigit() and len(phone_number) == 10:
            break
        else:
            print("Invalid Phone Number! It must contain digits, '0', and '10'.")

    while True:
        gender = input("Enter Customer Gender(Male/Female, or Others): ").strip()
        if gender in ["Male", "Female", "Other"]:
            break
        else:
            print("Invalid Gender! It must be Male, Female or Others.")


    with open("Customer_information.txt", "a") as file:
        file.write(f"{Customer_name},{customer_address},{Email},{phone_number},{gender}\n")
        print("\n" + "-" * 60)
        print("--- Customer Information Added Successfully ---")
        print("-" * 60)







def edit_customer():
    print("\n" + "=" * 60)
    print("EDIT CUSTOMER INFORMATION")
    print("=" * 60)

    if not os.path.isfile("Customer_information.txt"):
        print("No customer information found.")
        return

    with open("Customer_information.txt", "r") as file:
        lines = file.readlines()

    if len(lines) == 0:
        print("File is empty.")
        return

    for line in lines:
        data = line.strip().split(',')
        print(f"Name: {data[0]}, Address: {data[1]}, Email: {data[2]}")

    name_to_edit = input("Enter Customer Name to edit: ").strip()
    new_lines = []
    found = False

    for line in lines:
        data = line.strip().split(',')
        if data[0].lower() == name_to_edit.lower():
            found = True
            while True:
                New_Address = input("Enter New Address (Province): ").strip()
                if New_Address.replace(" ", "").isalpha():
                    break
                else:
                    print("Invalid address! Only alphabets are allowed.")

            while True:
                New_email = input("Enter New Email ID (abc1@gmail.com): ").strip()
                has_Alpha = False
                has_Numeric = False
                has_At = False
                ends_with_gmail = New_email.endswith("gmail.com")

                for ch in New_email:
                    if ch.isalpha():
                        has_Alpha = True
                    elif ch.isdigit():
                        has_Numeric = True
                    elif ch == "@":
                        has_At = True

                if has_Alpha and has_Numeric and has_At and ends_with_gmail:
                    break
                else:
                    print("Invalid Email! It must contain letters, digits, '@', and end with 'gmail.com'.")

            while True:
                New_phone = input("Enter New Phone Number (10 digits): ").strip()
                if New_phone.isdigit() and len(New_phone) == 10:
                    break
                else:
                    print("Invalid phone number! It must be exactly 10 digits.")

            while True:
                New_gender = input("Enter New Gender (Male/Female/Other): ").strip().capitalize()
                if New_gender in ["Male", "Female", "Other"]:
                    break
                else:
                    print("Invalid gender! Please enter Male, Female, or Other.")





            new_lines.append(f"{data[0]},{New_Address},{New_email},{New_phone},{New_gender}\n")
        else:
            new_lines.append(line)

    if found:
        with open("Customer_information.txt", "w") as file:
            file.writelines(new_lines)
        print(f"\nCustomer '{name_to_edit}' edited successfully.")
    else:
        print(f"No customer found with the name '{name_to_edit}'.")







def delete_customer():
    print("\n" + "=" * 60)
    print("DELETE CUSTOMER INFORMATION")
    print("=" * 60)

    if not os.path.isfile("Customer_information.txt"):
        print("No customer information found.")
        return

    with open("Customer_information.txt", "r") as file:
        lines = file.readlines()

    if len(lines) == 0:
        print("File is empty.")
        return

    for line in lines:
        data = line.strip().split(',')
        print(f"Name: {data[0]}, Address: {data[1]}, Email: {data[2]}, Phone Number: {data[3]}, Gender: {data[4]}")

    while True:
        name_to_delete = input("Enter Customer Name to delete: ").strip()
        if name_to_delete.replace(" ", "").isalpha():
            break
        else:
            print("Invalid name! Only alphabets allowed.")

    new_lines = []
    deleted = False

    for line in lines:
        data = line.strip().split(',')
        if data[0].lower() == name_to_delete.lower():
            deleted = True
            continue
        else:
            new_lines.append(line)

    if deleted:
        with open("Customer_information.txt", "w") as file:
            file.writelines(new_lines)
        print(f"\nCustomer '{name_to_delete}' deleted successfully.")
    else:
        print(f"No customer found with the name '{name_to_delete}'.")


def view_customer():
    print("\n" + "=" * 60)
    print("            VIEW CUSTOMER INFORMATION")
    print("=" * 60)

    if not os.path.isfile("Customer_information.txt"):
        print("No customer information file found.")
        return

    with open("Customer_information.txt", "r") as file:
        lines = file.readlines()

    if len(lines) == 0:
        print("No customer records found.")
        return

    count = 1
    for line in lines:
        data = line.strip().split(',')
        if len(data) == 5:
            print(f"{count}. Name: {data[0]}, Address: {data[1]}, Email: {data[2]}, Phone Number: {data[3]}, Gender: {data[4]}")
            count += 1
        else:
            print(f"{count}. Invalid data format in file.")
            count += 1

    print("=" * 60)




def manage_customer_a_e_d():
    while True:
        print("\n" + "=" * 60)
        print("     MANAGE  CUSTOMER")
        print("\n" + "=" * 60)
        print("1. Add Customer")
        print("2. Edit Customer")
        print("3. Delete Customer")
        print("4. View Customer")
        print("5. Exit")
        print()
        choice = input("Enter your choice: ")
        if choice == "1":
            print("Redirecting to adding customer Information")
            add_customer()
        elif choice == "2":
            print("Redirecting to editing customer Information")
            edit_customer()
        elif choice == "3":
            print("Redirecting to deleting customer Information")
            delete_customer()
        elif choice == "4":
            print("Redirecting to viewing customer Information")
            view_customer()
        elif choice == "5":
            print("Returning to Manager menu")
            break
        else:
            print("Invalid choice!!. Please try again (1-5).")
#manage_customer_a_e_d()

