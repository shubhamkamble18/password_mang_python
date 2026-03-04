from cryptography.fernet import Fernet
import os

KEY_FILE = "secret.key"


# ----------------------------
# KEY MANAGEMENT
# ----------------------------

def generate_key():
    """
    Generate a new encryption key and save it to a file.
    Run this only once.
    """
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as key_file:
        key_file.write(key)


def load_key():
    """
    Load the encryption key from the file.
    """
    return open(KEY_FILE, "rb").read()


# ----------------------------
# ENCRYPTION & DECRYPTION
# ----------------------------

def encrypt_password(password):
    """
    Encrypt a plain text password.
    """
    key = load_key()
    fernet = Fernet(key)
    encrypted = fernet.encrypt(password.encode())
    return encrypted.decode()


def decrypt_password(encrypted_password):
    """
    Decrypt the encrypted password.
    """
    key = load_key()
    fernet = Fernet(key)
    decrypted = fernet.decrypt(encrypted_password.encode())
    return decrypted.decode()

# AUTO CREATE KEY (IF NOT EXISTS)

if not os.path.exists(KEY_FILE):
    generate_key()