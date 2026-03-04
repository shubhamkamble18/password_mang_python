import hashlib
from database import (
    create_tables,
    register_user,
    login_user,
    add_password,
    get_passwords,
    delete_password
)
from encryption import encrypt_password, decrypt_password
from utils import generate_password, check_password_strength

# HASH MASTER PASSWORD

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# REGISTER USER

def register():
    username = input("Enter username: ")
    password = input("Enter master password: ")

    hashed = hash_password(password)
    success = register_user(username, hashed)

    if success:
        print("✅ User registered successfully!\n")
    else:
        print("❌ Username already exists!\n")


# LOGIN USER

def login():
    username = input("Enter username: ")
    password = input("Enter master password: ")

    hashed = hash_password(password)
    user_id = login_user(username, hashed)

    if user_id:
        print("✅ Login successful!\n")
        return user_id
    else:
        print("❌ Invalid credentials!\n")
        return None


# PASSWORD MENU

def password_menu(user_id):
    while True:
        print("\n===== PASSWORD MANAGER =====")
        print("1. Add Password")
        print("2. View Passwords")
        print("3. Delete Password")
        print("4. Generate Strong Password")
        print("5. Logout")

        choice = input("Choose option: ")

        # ADD PASSWORD
        if choice == "1":
            website = input("Website: ")
            email = input("Email: ")

            use_generated = input("Generate strong password? (y/n): ")

            if use_generated.lower() == "y":
                password = generate_password(14)
                print("Generated Password:", password)
            else:
                password = input("Enter password: ")

            strength = check_password_strength(password)
            print("Password Strength:", strength)

            encrypted = encrypt_password(password)
            add_password(user_id, website, email, encrypted)

            print("✅ Password saved successfully!")

        # VIEW PASSWORDS
        elif choice == "2":
            passwords = get_passwords(user_id)

            if not passwords:
                print("No saved passwords.")
            else:
                for pwd in passwords:
                    decrypted = decrypt_password(pwd[3])
                    print("\n--------------------")
                    print(f"ID: {pwd[0]}")
                    print(f"Website: {pwd[1]}")
                    print(f"Email: {pwd[2]}")
                    print(f"Password: {decrypted}")

        # DELETE PASSWORD
        elif choice == "3":
            password_id = input("Enter ID to delete: ")
            delete_password(password_id, user_id)
            print("✅ Password deleted.")

        # GENERATE PASSWORD ONLY
        elif choice == "4":
            new_pass = generate_password(16)
            print("🔐 Strong Password:", new_pass)
            print("Strength:", check_password_strength(new_pass))

        # LOGOUT
        elif choice == "5":
            print("Logging out...\n")
            break

        else:
            print("Invalid option.")


# MAIN APPLICATION

def main():
    create_tables()

    while True:
        print("==== SECURE PASSWORD MANAGER ====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            register()

        elif choice == "2":
            user_id = login()
            if user_id:
                password_menu(user_id)

        elif choice == "3":
            print("Goodbye 👋")
            break

        else:
            print("Invalid option.\n")


if __name__ == "__main__":
    main()