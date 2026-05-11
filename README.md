# CLI Password Manager

A small Python password manager that runs in the terminal. I built this to learn how encryption actually works in practice instead of just reading about it.

You set one master password. Everything else gets encrypted with it and saved in a local JSON file. Nothing leaves your machine.

## What it can do

- Save accounts (username + password) for any service
- Get them back when you need them
- Generate strong random passwords
- List and delete saved entries

## How the encryption works (short version)

Your master password is run through PBKDF2 with a random salt to produce a 32-byte key. That key is used by Fernet to encrypt each password before it gets saved.

The master password itself is never stored. To check if you typed it correctly, the app encrypts the word `"verified"` once at setup and tries to decrypt it on every login. If the decryption fails, the password was wrong.

## Install

```bash
git clone https://github.com/<your-username>/cli-password-manager.git
cd cli-password-manager

python -m venv venv
venv\Scripts\activate         # Windows
source venv/bin/activate      # macOS / Linux

pip install -r requirements.txt
```

## Use

```bash
python main.py add gmail              # save a new account
python main.py get gmail              # show username + password
python main.py list                   # show all saved services
python main.py delete gmail           # remove an account
python main.py generate               # print a random password
python main.py generate --length 24   # custom length
```

The first time you run `add`, it asks you to create a master password. Every command after that asks for it before doing anything sensitive.

## Files

```
main.py          CLI commands
encryption.py    key derivation + encrypt / decrypt
database.py      reads and writes data.json
utils.py         password generator + master password handling
data.json        encrypted storage (created on first use, ignored by git)
```

## A few things to keep in mind

- If you forget your master password, your data is gone. There's no recovery.
- `data.json` is in `.gitignore` for a reason — never commit it.
- This is a learning project. If you actually need a serious password manager, use Bitwarden or `pass`.

## License

MIT
