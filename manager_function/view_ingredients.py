# View ingridents from Chef function

file_name = "ingredients.txt"
def view_food_ingredients():
    print()
    print("_"*50)
    print("\n-""-+-+-+-+-view Food Items-+-+-+-+-+-")
    print("-"*50)
    with open(file_name, "r") as f:
        lines = f.readlines()
        if not lines:
            print("Menu is Empty.")
        else:
            for line in lines:
                print(line.strip())

