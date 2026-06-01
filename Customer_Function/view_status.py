
import os

def view_order_status():
    print("\n" + "=" * 60)
    print("              All Customer Orders ")
    print("=" * 60)

    file_name = "order_chef.txt"

    if os.path.exists(file_name):
        with open(file_name, "r") as f:
            lines = f.readlines()

        if not lines:
            print("\n  No orders found.")
        else:
            print(f"{'Order ID':<10} {'Name':<20} {'Food Item':<20} {'Status'}")
            print("-" * 60)
            for line in lines:
                parts = line.strip().split("|")
                if len(parts) == 4:
                    order_id, name, item, status = parts
                    print(f"{order_id:<10} {name:<20} {item:<20} {status}")
            print("-" * 60)
    else:
        print("\n File not found. Make sure 'order_chef.txt' exists.")

    print("\n Press 1 to return to menu.")
    while True:
        option = input("Enter choice: ").strip()
        if option == "1":
            print(" Returning to Menu...")
            return
        else:
            print(" Invalid input. Please enter 1 to return.")
#view_order_status()