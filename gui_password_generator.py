import tkinter as tk
from tkinter import messagebox, font
import random
import string
import os

letters = string.ascii_letters
numbers = string.digits
symbols = '!@#$%^&*()-+'
all_characters = letters + numbers + symbols


def generate_password(length):
    try:
        length = int(length)
    except ValueError:
        raise ValueError("Length must be an integer")
    if length < 3:
        length = 3
    required = [random.choice(letters), random.choice(numbers), random.choice(symbols)]
    for _ in range(length - 3):
        required.append(random.choice(all_characters))
    random.shuffle(required)
    return ''.join(required)


def on_generate():
    length = length_var.get()
    try:
        pw = generate_password(length)
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter a valid integer for length.")
        return
    result_var.set(pw)
    if save_var.get():
        try:
            with open('passwords.txt', 'a') as f:
                f.write(pw + '\n')
            status_var.set('Saved to passwords.txt')
        except Exception as e:
            status_var.set(f'Save failed: {e}')
    else:
        status_var.set('Not saved')


def on_copy():
    pw = result_var.get()
    if pw:
        root.clipboard_clear()
        root.clipboard_append(pw)
        status_var.set('Copied to clipboard')


root = tk.Tk()
root.title('PyPassword Generator')
root.geometry('460x280')
root.minsize(360, 240)
root.resizable(True, True)

# Color palette (subtle, pleasing)
BG = '#f3f6f9'          # window background
CARD = '#ffffff'        # inner card/frame
PRIMARY = '#2b8fbf'     # primary button
PRIMARY_HOVER = '#1f6f9a'
ACCENT = '#4caf50'      # copy button
TEXT = '#263238'        # primary text
MUTED = '#64748b'       # secondary text

root.configure(bg=BG)

base_font = font.nametofont('TkDefaultFont')
base_font.configure(family='Segoe UI', size=10)
heading_font = font.Font(family='Segoe UI', size=14, weight='bold')
button_font = font.Font(family='Segoe UI', size=10)

length_var = tk.StringVar(value='12')
save_var = tk.BooleanVar(value=False)
result_var = tk.StringVar()
status_var = tk.StringVar()

card = tk.Frame(root, bg=CARD, padx=16, pady=14, bd=0, relief='flat')
card.pack(fill='both', expand=True, padx=20, pady=20)
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

def resize_fonts(event):
    new_width = max(360, event.width)
    base_size = max(9, min(12, round(new_width / 40)))
    heading_size = max(12, min(18, round(new_width / 28)))
    button_size = max(9, min(12, round(new_width / 48)))
    base_font.configure(size=base_size)
    heading_font.configure(size=heading_size)
    button_font.configure(size=button_size)

root.bind('<Configure>', resize_fonts)

tk.Label(card, text='PyPassword Generator', bg=CARD, fg=TEXT, font=heading_font).grid(row=0, column=0, columnspan=2, sticky='w')
tk.Label(card, text='Password length:', bg=CARD, fg=MUTED, font=base_font).grid(row=1, column=0, sticky='w', pady=(8, 0))
tk.Entry(card, textvariable=length_var, width=6, bg='#fbfdff', bd=1, relief='solid', font=base_font).grid(row=1, column=1, sticky='we', pady=(8, 0), padx=(8, 0))

tk.Checkbutton(card, text='Save to passwords.txt', variable=save_var, bg=CARD, fg=MUTED, activebackground=CARD, activeforeground=TEXT, selectcolor=CARD, font=base_font).grid(row=2, column=0, columnspan=2, sticky='w', pady=(8, 0))

gen_btn = tk.Button(card, text='Generate', command=on_generate, bg=PRIMARY, fg='white', activebackground=PRIMARY_HOVER, bd=0, padx=10, pady=6, font=button_font)
gen_btn.grid(row=3, column=0, pady=10, sticky='we', padx=(0, 6))
copy_btn = tk.Button(card, text='Copy', command=on_copy, bg=ACCENT, fg='white', activebackground='#3b8e3d', bd=0, padx=10, pady=6, font=button_font)
copy_btn.grid(row=3, column=1, pady=10, sticky='we', padx=(6, 0))

result_entry = tk.Entry(card, textvariable=result_var, bg='#fbfdff', bd=1, relief='solid', state='readonly', font=base_font)
result_entry.grid(row=4, column=0, columnspan=2, sticky='we', pady=(4, 8))

tk.Label(card, textvariable=status_var, bg=CARD, fg=MUTED, font=base_font).grid(row=5, column=0, columnspan=2, sticky='w')

# Make columns and rows expand evenly
card.grid_columnconfigure(0, weight=1)
card.grid_columnconfigure(1, weight=1)
for i in range(6):
    card.grid_rowconfigure(i, weight=1)

root.mainloop()
