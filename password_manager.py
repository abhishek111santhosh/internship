import os
import sys

try:
    from cryptography.fernet import Fernet
except ImportError:
    sys.exit("Missing dependency: install with 'python -m pip install cryptography'")


def write_key(path="key.key"):
    """Generate a new Fernet key and save it to path."""
    key = Fernet.generate_key()
    with open(path, "wb") as key_file:
        key_file.write(key)
    return key 


def load_key(path="key.key"):
    """Load the Fernet key from path, creating it if missing."""
    if not os.path.exists(path):
        return write_key(path)

    with open(path, "rb") as f:
        key = f.read()

    try:
        Fernet(key)
    except (ValueError, TypeError):
        backup_path = f"{path}.bak"
        os.replace(path, backup_path)
        print(f"Warning: invalid key file detected. Backed up corrupted key to {backup_path}")
        print("A new key has been generated. Existing passwords will not decrypt with the new key.")
        return write_key(path)

    return key


# Initialize encryption setup
key = load_key()
fer = Fernet(key)


def view():
    """Read, decrypt, and display saved passwords safely."""
    if not os.path.exists('passwords.txt'):
        print("No passwords saved yet. Use 'add' mode to save one!")
        return

    with open('passwords.txt', 'r') as f:
        for line in f:
            data = line.rstrip()
            if not data or "|" not in data:  # Skips empty or corrupted lines safely
                continue

            user, passw = data.split("|", 1)
            try:
                decrypted_password = fer.decrypt(passw.encode()).decode()
                print(f"User: {user} | Password: {decrypted_password}")
            except Exception:
                print(f"User: {user} | Password: [Error Decrypting - Key mismatch or corrupt data]")


def add():
    """Encrypt and append a new password to the file."""
    name = input('Account Name: ')
    pwd = input("Password: ")

    with open('passwords.txt', 'a') as f:
        encrypted_password = fer.encrypt(pwd.encode()).decode()
        f.write(f"{name}|{encrypted_password}\n")
    print(f"Password for '{name}' added successfully.")


# Main application loop relocated to the bottom
if __name__ == "__main__":
    print(f"Loaded key from {os.path.abspath('key.key')}\n")
    
    while True:
        mode = input("Would you like to add a new password or view existing ones (view, add), press q to quit? ").lower().strip()
        
        if mode == "q":
            print("Goodbye!")
            break
        elif mode == "view":
            view()
        elif mode == "add":
            add()
        else:
            print("Invalid mode. Please try again.")
        print("-" * 40)  # Separator line for cleaner terminal UI
        print