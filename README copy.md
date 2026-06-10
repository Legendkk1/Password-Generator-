# PyPassword Generator (GUI)

Simple GUI for the existing password generator.

How to run
- Make sure you have Python 3 installed.
- From this folder run:

```bash
python gui_password_generator.py
```

What it does
- Lets you choose a password length, generate a password, copy it to clipboard, and optionally save it to `passwords.txt`.

How I did it (short / plain language)
- Used Python's built-in `tkinter` for a small window with input controls.
- Kept the password logic similar to the original script: ensure at least one letter, one number, and one symbol.
- For the remaining characters I mixed letters, numbers, and symbols together for a stronger password.
- Implemented input validation (non-integer lengths show an error) and simple save-to-file behavior (appends to `passwords.txt`).

Notes & improvements
- Saved passwords are plain text in `passwords.txt` — avoid storing sensitive passwords there.
- You can further improve: stronger entropy sources, password preview toggles, or encrypted storage.
