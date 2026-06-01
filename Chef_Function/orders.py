# cheforders.py


import os

def view_orders():
    print("\n======================= View Orders ================================")

    file_path = "Customer_order.txt"


    # Check if file exists
    if not os.path.exists(file_path):
        print("Orders file not found.")
        return

    # Read the file
    with open(file_path, "r") as file:
        lines = file.readlines()

    # Check if file is empty
    if not lines:
        print("No orders found.")
        return

    # Display each valid order
    for line in lines:
        parts = line.strip().split("|")
        if len(parts) == 4:
            print(f"Order ID: {parts[0]} | Customer: {parts[1]} | Item: {parts[2]} | Status: {parts[3]}")
        else:
            print(f"{line.strip()}")



def update_order_status():
    file_paath = "orders_chef.txt"
    #view_orders()
    order_id = input("Enter order ID to update: ").strip()
    found = False

    # Read all orders
    print("Orders from customer")
    with open(file_paath, "r") as file:
        lines = file.readlines()

    # Update the matching order
    for i in range(len(lines)):
        parts = lines[i].strip().split("|")
        if parts[0] == order_id:
            # Ask until valid status is entered
            while True:
                new_status = input("Enter new status (In Progress / Completed): ").strip().lower()
                if new_status in ["in progress", "completed"]:
                    # Capitalize each word (title case)
                    new_status = new_status.title()
                    break
                else:
                    print("Invalid status. Try again. (Options: In Progress / Completed)")

            parts[3] = new_status  # Update the status (index 3)
            lines[i] = "|".join(parts) + "\n"
            found = True
            break

    if not found:
        print("Order ID not found.")
        return

    # Write back updated orders
    with open(file_paath, "w") as file:
        file.writelines(lines)

    print("Order status updated successfully.")

#update_order_status()
#view_orders()
