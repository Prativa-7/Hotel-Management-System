import os

file_path = "customer_profile.txt"
def update_customer():

  if os.path.exists(file_path):
     with open(file_path, "r") as f:
        line = f.readline().strip()
     if "," in line:

         current_username, current_pwd = line.split(",")

         print("\n--- Update Admin Profile---")
         print(f"current Username: {current_username}")
         print(f"current Password: {current_pwd}")

         while True:
             new_username = input("Enter new username: ").strip()
             if new_username.isalpha():
              break
             else:
                 print("Username must only contain Alphabet! Try Again ")
# update password
         while True:
            new_pwd = input("Enter new Password: ").strip()

            if len(new_pwd) != 8:
               print("Password length Must be 8 characters long ")
               continue

            has_alphabet = False
            has_digit = False
            has_special = False
            special_characters = "~`!@#$%^&*_-+={}{}|\:;?/<>,."

            for char in new_pwd:
              if char.isalpha():
                has_alphabet = True
              elif char.isdigit():
                has_digit = True
              elif char in special_characters:
                has_special = True

            if has_alphabet and has_digit and has_special:
               break
            else:
                print("Password must contain Alphabet, digit and special character")

         with open(file_path, "w") as f:
            f.write(f"{new_username},{new_pwd}")
         print("customer Profile Updates Successfully.")

     else:
        print("invalid customer profile format")
  else:
     print("customer_profile.txt does not found!! profile not updated")

#update_customer()


#customer Profile should update in Customer-information.txt