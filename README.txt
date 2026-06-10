Short explanation of password_generator.py

Purpose:
- Generates a random password, prints it, and optionally saves it to passwords.txt.

How it works (brief):
- Defines character sets: letters, numbers, symbols.
- Asks the user for desired password length (minimum 3).
- Ensures the password includes at least one letter, one number, and one symbol by selecting one of each.
- Fills the remaining characters with random letters, shuffles them, and joins into a password string.
- Prints the password and asks whether to save it; if yes, appends the password to passwords.txt in the same folder.

Notes / quick improvements:
- Extra characters are only letters (you may want to include numbers/symbols too).
- Consider validating non-numeric input for length and handling empty or unexpected responses.
- Saving appends plain passwords to a file — be careful with security and permissions.

Usage:
- Run the script, enter a number for length, then answer 'yes' or 'no' to save.
