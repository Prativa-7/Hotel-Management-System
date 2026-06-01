def send_feedback_to_admin():
    file_name = "../feedback.txt"
    print("\n" + "=" * 60)
    print("             Send Feedback to Admin ")
    print("=" * 60)

    while True:
        name = input("Enter your name: ").strip()

        #  validation of name
        valid = True
        if len(name) == 0:
            valid = False
        else:
            for char in name:
                if not (char.isalpha() or char.isspace()):
                    valid = False
                    break

        if valid:
            break
        else:
            print(" Name must only contain letters and spaces. Try again...\n")

    # Validate feedback input
    while True:
        feedback = input("Enter your honest feedback: ").strip()
        if feedback:
            break
        else:
            print(" Feedback cannot be empty. Please enter your feedback.\n")

    # Write feedback to file
    with open(file_name, "a") as f:
        f.write(f"From: {name}\n")
        f.write(f"Feedback: {feedback}\n")
        f.write("-" * 40 + "\n")

    print("\n Thank you for your valuable feedback, " + name + "!")
    print(" Returning to Customer Menu...")


#send_feedback_to_admin()