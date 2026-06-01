def view_sales_report():
    # sales report : [year, month, chef, amount]
    sales = [
        ["2025", "January", "Shova Khanal", "50000"],
        ["2025", "January", "Mohit Khanal", "60000"],
        ["2025", "February", "Dan Newton", "45000"],
        ["2025", "March", "Sajina Aanga", "40000"],
        ["2025", "April", "Shova Khanal", "52000"],
        ["2025", "May", "Mohit Khanal", "61000"],
        ["2025", "June", "Dan Newton", "47000"],
        ["2025", "July", "Sajina Aanga", "42000"],
        ["2025", "August", "Shova Khanal", "53000"],
        ["2025", "September", "Mohit Khanal", "62000"]
    ]

    print("\n" + "=" * 70)
    print(" " * 20 + "  SALES REPORT MENU  ")
    print("=" * 70)
    print("1. Show all sales")
    print("2. Show sales by month")
    print("3. Show sales by chef")
    print("4. Go back to Admin Function")
    print("=" * 70)
    print()

    while True:
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            print("\n" + "-" * 70)
            print("  ALL SALES REPORT")
            print("-" * 70)
            print(f"{'Year':<8} | {'Month':<10} | {'Chef':<15} | {'Amount':>10}")
            print("-" * 70)
            for record in sales:
                print(f"{record[0]:<8} | {record[1]:<10} | {record[2]:<15} | RM {record[3]:>9}")
            print("-" * 70)

        elif choice == "2":
            print("\n" + "-" * 70)
            print("  SALES REPORT BY MONTH")
            print("-" * 70)
            month_search = input("Enter the month (January - September): ").strip()
            month_count = 0

            print(f"\nResults for month: {month_search.capitalize()}")
            print(f"{'Year':<8} | {'Month':<10} | {'Chef':<15} | {'Amount':>10}")
            print("-" * 70)
            for record in sales:
                if record[1].lower() == month_search.lower():
                    print(f"{record[0]:<8} | {record[1]:<10} | {record[2]:<15} | RM {record[3]:>9}")
                    month_count += 1

            if month_count == 0:
                print(f"No sales report found for month '{month_search}'.")
            print("-" * 70)

        elif choice == "3":
            print("\n" + "-" * 70)
            print("  SALES REPORT BY CHEF")
            print("-" * 70)
            chef_search = input("Enter the exact chef name: ").strip()
            chef_count = 0

            print(f"\nResults for chef: {chef_search}")
            print(f"{'Year':<8} | {'Month':<10} | {'Chef':<15} | {'Amount':>10}")
            print("-" * 70)
            for record in sales:
                if record[2].lower() == chef_search.lower():
                    print(f"{record[0]:<8} | {record[1]:<10} | {record[2]:<15} | RM {record[3]:>9}")
                    chef_count += 1

            if chef_count == 0:
                print(f"No sales report found for chef '{chef_search}'.")
            print("-" * 70)

        elif choice == "4":
            print("\nReturning to Admin Function...\n")
            break

        else:
            print(" Invalid choice. Please try again (1-4).")
#view_sales_report()













