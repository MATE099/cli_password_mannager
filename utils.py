import base64
import getpass
import secrets
import string

from cryptography.fernet import InvalidToken

from encryption import decrypt, derive_key, encrypt, generate_salt


def generate_password(length=16):
    chars = string.ascii_letters + string.digits + string.punctuation
    return "".join(secrets.choice(chars) for _ in range(length))


def setup_master_password(db):
    password = getpass.getpass("Create master password: ")
    confirm = getpass.getpass("Confirm master password: ")

    if not password:
        raise ValueError("Master password cannot be empty.")

    if password != confirm:
        raise ValueError("Passwords do not match.")

    salt = generate_salt()
    key = derive_key(password, salt)

    db["salt"] = base64.b64encode(salt).decode()
    db["check"] = encrypt("verified", key)
    return key


def unlock_vault(db):
    password = getpass.getpass("Enter master password: ")
    salt = base64.b64decode(db["salt"])
    key = derive_key(password, salt)

    try:
        decrypt(db["check"], key)
    except InvalidToken as error:
        raise ValueError("Wrong master password.") from error

    return key
