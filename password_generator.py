import random

letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
numbers = '0123456789'
symbols = '!@#$%^&*()-+'
all_characters = letters + numbers + symbols


def generate_password(length):
    try:
        length = int(length)
    except (ValueError, TypeError):
        raise ValueError('Length must be an integer')
    if length < 3:
        length = 3
    required_chars = [
        random.choice(letters),
        random.choice(numbers),
        random.choice(symbols)
    ]
    for _ in range(length - 3):
        required_chars.append(random.choice(all_characters))
    random.shuffle(required_chars)
    return ''.join(required_chars)


if __name__ == '__main__':
    print('Welcome to the PyPassword Generator!')
    length_input = input('How many characters would you like your password to have? ')
    try:
        password = generate_password(length_input)
    except ValueError:
        print('Invalid input; using default length 12.')
        password = generate_password(12)

    print('\nYour super strong password is: ' + password)

    save = input('Do you want to save your password to a file? (yes or no) ')
    if save.lower() == 'yes':
        try:
            with open('passwords.txt', 'a') as file:
                file.write(password + '\n')
            print('Password saved to passwords.txt')
        except Exception as e:
            print('Failed to save password:', e)
    else:
        print('Password not saved.')