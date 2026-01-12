#!/usr/bin/env python3

"""
Secure Password Manager
Author: Katlego Motsoaledi
Purpose:
    This program is an educational password manager designed to demonstrate
    core cybersecurity concepts such as encryption, key derivation, secure
    password storage, and threat-aware programming using Python on Kali Linux.
"""

# ===============================
# IMPORT REQUIRED MODULES
# ===============================

# os: Used for interacting with the operating system (file checks, random bytes)
import os

# json: Used to store encrypted passwords in a structured format
import json

# base64: Used to encode encryption keys into a safe format
import base64

# getpass: Used to securely input passwords without displaying them on screen
import getpass

# Fernet: Provides symmetric encryption (AES + authentication)
from cryptography.fernet import Fernet

# PBKDF2HMAC: Used to derive a strong encryption key from a weak password
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

# hashes: Provides cryptographic hashing algorithms (SHA-256)
from cryptography.hazmat.primitives import hashes

# ===============================
# CONSTANTS (FILES USED BY PROGRAM)
# ===============================

# This file stores the cryptographic salt and derived encryption key
KEY_FILE = "key.key"

# This file stores encrypted passwords in JSON format
PASSWORD_FILE = "passwords.json"

# ===============================
# KEY DERIVATION AND STORAGE
# ===============================

def generate_salt():
    """
    Generates a cryptographically secure random salt.

    A salt is random data added to a password before key derivation.
    It protects against rainbow table attacks and ensures uniqueness.
    """
    return os.urandom(16)  # 16 bytes is an industry-standard salt length


def derive_key(master_password, salt):
    """
    Derives a strong encryption key from the master password using PBKDF2.

    Arguments:
        master_password (str): The password entered by the user
        salt (bytes): Random salt value

    Returns:
        bytes: A Base64-encoded encryption key suitable for Fernet
    """
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),   # Secure hashing algorithm
        length=32,                   # 32 bytes = 256-bit key (AES standard)
        salt=salt,                   # Unique salt
        iterations=100000,           # Slows down brute-force attacks
    )

    # Convert password to bytes and derive the key
    key = kdf.derive(master_password.encode())

    # Fernet requires the key to be Base64-encoded
    return base64.urlsafe_b64encode(key)


def save_key(salt, key):
    """
    Saves the salt and encryption key to disk.

    The salt is stored first, followed by the key.
    This allows us to reconstruct the same key later.
    """
    with open(KEY_FILE, "wb") as f:
        f.write(salt + key)


def load_key():
    """
    Loads the salt and encryption key from disk.

    Returns:
        tuple: (salt, key)
    """
    with open(KEY_FILE, "rb") as f:
        data = f.read()

    salt = data[:16]   # First 16 bytes are the salt
    key = data[16:]    # Remaining bytes are the key

    return salt, key


def get_fernet(key):
    """
    Creates a Fernet encryption object using the derived key.

    This object is responsible for encrypting and decrypting passwords.
    """
    return Fernet(key)

# ===============================
# PASSWORD ENCRYPTION & STORAGE
# ===============================

def encrypt_password(fernet, password):
    """
    Encrypts a plain-text password.

    Arguments:
        fernet (Fernet): Encryption object
        password (str): Plain-text password

    Returns:
        str: Encrypted password (Base64-encoded string)
    """
    encrypted = fernet.encrypt(password.encode())
    return encrypted.decode()


def decrypt_password(fernet, encrypted_password):
    """
    Decrypts an encrypted password back into plain text.

    Arguments:
        fernet (Fernet): Encryption object
        encrypted_password (str): Encrypted password

    Returns:
        str: Decrypted plain-text password
    """
    decrypted = fernet.decrypt(encrypted_password.encode())
    return decrypted.decode()


def load_passwords():
    """
    Loads stored encrypted passwords from disk.

    Returns:
        dict: Dictionary of stored passwords
    """
    if not os.path.exists(PASSWORD_FILE):
        return {}

    with open(PASSWORD_FILE, "r") as f:
        return json.load(f)


def save_passwords(passwords):
    """
    Saves encrypted passwords to disk in JSON format.
    """
    with open(PASSWORD_FILE, "w") as f:
        json.dump(passwords, f, indent=4)

# ===============================
# USER OPERATIONS
# ===============================

def add_password(fernet):
    """
    Adds a new password entry.

    The password is encrypted before being saved.
    """
    service = input("Enter service name: ")
    password = getpass.getpass("Enter password: ")

    passwords = load_passwords()
    passwords[service] = encrypt_password(fernet, password)

    save_passwords(passwords)
    print("Password saved securely.")


def retrieve_password(fernet):
    """
    Retrieves and decrypts a stored password.
    """
    service = input("Enter service name: ")
    passwords = load_passwords()

    if service not in passwords:
        print("Service not found.")
        return

    decrypted = decrypt_password(fernet, passwords[service])
    print(f"Password for {service}: {decrypted}")

# ===============================
# AUTHENTICATION & MAIN PROGRAM
# ===============================

def authenticate_user():
    """
    Handles master password authentication.

    - If this is the first run, a new key is generated and saved.
    - If not, the existing salt is used to derive the correct key.
    """
    master_password = getpass.getpass("Enter master password: ")

    if not os.path.exists(KEY_FILE):
        salt = generate_salt()
        key = derive_key(master_password, salt)
        save_key(salt, key)
        print("New encryption key created.")
    else:
        salt, _ = load_key()
        key = derive_key(master_password, salt)

    return key


def show_menu():
    """
    Displays the main menu options.
    """
    print("\n=== Password Manager Menu ===")
    print("1. Add a new password")
    print("2. Retrieve a password")
    print("3. Exit")


def main():
    """
    Main control loop of the program.
    """
    print("=== Secure Password Manager ===")

    try:
        key = authenticate_user()
        fernet = get_fernet(key)
    except Exception:
        print("Authentication failed.")
        return

    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            add_password(fernet)
        elif choice == "2":
            retrieve_password(fernet)
        elif choice == "3":
            print("Exiting securely.")
            break
        else:
            print("Invalid option.")


# ===============================
# PROGRAM ENTRY POINT
# ===============================

if __name__ == "__main__":
    main()

