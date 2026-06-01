import os


def view_customer_feedback():
   #FeedBack_Path = "feedback.txt"

    print("\n" + "=" * 60)
    print("           Customer Feedback Viewer ")
    print("=" * 60)

    if os.path.exists("feedback.txt"):
        with open("feedback.txt", "r") as f:
            content = f.read().strip()
            if content == "":
                print("\nNo feedback available from customers yet.")
            else:
                print("\nCustomer Feedback:\n")
                print(content)
                print("\n" + "=" * 60)
    else:
        print("\nFeedback file does not exist at path:", "feedback.txt")
        return
#view_customer_feedback()