import argparse
import getpass
import sys

from database import (
    add_entry,
    delete_entry,
    get_entry,
    list_entries,
    load_db,
    save_db,
)
from encryption import decrypt, encrypt
from utils import generate_password, setup_master_password, unlock_vault


def get_key(db):
    if db["salt"] is None:
        print("First run — let's create your master password.")
        return setup_master_password(db)
    return unlock_vault(db)


def cmd_add(args):
    db = load_db()
    key = get_key(db)

    username = input("Username: ")
    password = getpass.getpass("Password (leave empty to auto-generate): ")
    if not password:
        password = generate_password()
        print(f"Generated password: {password}")

    add_entry(db, args.service, username, encrypt(password, key))
    save_db(db)
    print(f"Saved entry for '{args.service}'.")


def cmd_get(args):
    db = load_db()
    key = get_key(db)

    entry = get_entry(db, args.service)
    if not entry:
        print(f"No entry for '{args.service}'.")
        return

    print(f"Service:  {args.service}")
    print(f"Username: {entry['username']}")
    print(f"Password: {decrypt(entry['password'], key)}")


def cmd_list(args):
    db = load_db()
    if db["salt"] is None:
        print("No vault yet. Add an entry first.")
        return

    services = list_entries(db)
    if not services:
        print("Vault is empty.")
        return

    print("Saved services:")
    for service in services:
        print(f"  - {service}")


def cmd_delete(args):
    db = load_db()
    get_key(db)

    if delete_entry(db, args.service) is None:
        print(f"No entry for '{args.service}'.")
        return

    save_db(db)
    print(f"Deleted entry for '{args.service}'.")


def cmd_generate(args):
    print(generate_password(args.length))


def build_parser():
    parser = argparse.ArgumentParser(description="A simple CLI password manager.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Add a new credential")
    p_add.add_argument("service")
    p_add.set_defaults(func=cmd_add)

    p_get = sub.add_parser("get", help="Retrieve a credential")
    p_get.add_argument("service")
    p_get.set_defaults(func=cmd_get)

    p_list = sub.add_parser("list", help="List all saved services")
    p_list.set_defaults(func=cmd_list)

    p_delete = sub.add_parser("delete", help="Delete a credential")
    p_delete.add_argument("service")
    p_delete.set_defaults(func=cmd_delete)

    p_gen = sub.add_parser("generate", help="Generate a strong random password")
    p_gen.add_argument("--length", type=int, default=16)
    p_gen.set_defaults(func=cmd_generate)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    try:
        args.func(args)
    except ValueError as error:
        print(f"Error: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
