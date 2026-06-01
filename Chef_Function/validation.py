# validation.py

# Check if value is a valid number
def is_valid_number(value):
    value = value.strip()
    if value.isdigit():
        return True
    else:
        print("Please enter a valid number.")
        return False

# Check if value is not empty
def is_not_empty(value):
    value = value.strip()
    if value != "":
        return True
    else:
        print("This field cannot be empty.")
        return False
