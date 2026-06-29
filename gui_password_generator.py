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
root.minsize(420, 260)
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

label_font = font.Font(family='Segoe UI', size=10)
heading_font = font.Font(family='Segoe UI', size=16, weight='bold')
button_font = font.Font(family='Segoe UI', size=11)
entry_font = font.Font(family='Segoe UI', size=10)
status_font = font.Font(family='Segoe UI', size=9)

length_var = tk.StringVar(value='12')
save_var = tk.BooleanVar(value=False)
result_var = tk.StringVar()
status_var = tk.StringVar()

card = tk.Frame(root, bg=CARD, padx=16, pady=14, bd=0, relief='flat')
card.grid(row=0, column=0, sticky='nsew', padx=18, pady=18)
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

heading_label = tk.Label(card, text='PyPassword Generator', bg=CARD, fg=TEXT, font=heading_font)
length_label = tk.Label(card, text='Password length:', bg=CARD, fg=MUTED, font=label_font)
length_entry = tk.Entry(card, textvariable=length_var, width=8, bg='#fbfdff', bd=1, relief='solid', font=entry_font)
save_check = tk.Checkbutton(card, text='Save to passwords.txt', variable=save_var, bg=CARD, fg=MUTED, activebackground=CARD, activeforeground=TEXT, selectcolor=CARD, font=label_font)
gen_btn = tk.Button(card, text='Generate', command=on_generate, bg=PRIMARY, fg='white', activebackground=PRIMARY_HOVER, bd=0, padx=10, pady=6, font=button_font)
copy_btn = tk.Button(card, text='Copy', command=on_copy, bg=ACCENT, fg='white', activebackground='#3b8e3d', bd=0, padx=10, pady=6, font=button_font)
result_entry = tk.Entry(card, textvariable=result_var, bg='#fbfdff', bd=1, relief='solid', state='readonly', font=entry_font)
status_label = tk.Label(card, textvariable=status_var, bg=CARD, fg=MUTED, font=status_font)

heading_label.grid(row=0, column=0, columnspan=2, sticky='w')
length_label.grid(row=1, column=0, sticky='w', pady=(12, 0))
length_entry.grid(row=1, column=1, sticky='ew', pady=(12, 0), padx=(10, 0))
save_check.grid(row=2, column=0, columnspan=2, sticky='w', pady=(10, 0))
gen_btn.grid(row=3, column=0, pady=10, sticky='ew', padx=(0, 6))
copy_btn.grid(row=3, column=1, pady=10, sticky='ew', padx=(6, 0))
result_entry.grid(row=4, column=0, columnspan=2, sticky='ew', pady=(4, 8))
status_label.grid(row=5, column=0, columnspan=2, sticky='ew')

card.grid_columnconfigure(0, weight=1)
card.grid_columnconfigure(1, weight=1)
for i in range(6):
    card.grid_rowconfigure(i, weight=1)


def resize_fonts(event=None):
    if event is None:
        new_width = max(420, root.winfo_width() or 460)
        new_height = max(260, root.winfo_height() or 280)
    else:
        new_width = max(420, event.width)
        new_height = max(260, event.height)

    scale = min(new_width / 460, new_height / 320)
    scale = max(0.8, min(1.25, scale))

    base_size = max(10, min(16, int(10 * scale + 2)))
    heading_size = max(16, min(25, int(16 * scale + 2)))
    button_size = max(10, min(15, int(10 * scale + 2)))
    status_size = max(9, min(12, int(9 * scale + 1)))

    label_font.configure(size=base_size)
    entry_font.configure(size=base_size)
    button_font.configure(size=button_size)
    heading_font.configure(size=heading_size)
    status_font.configure(size=status_size)

    card.configure(padx=max(14, int(18 * scale)), pady=max(14, int(18 * scale)))
    length_entry.configure(width=max(6, int(8 * scale)))
    gen_btn.configure(padx=max(8, int(10 * scale)), pady=max(6, int(8 * scale)))
    copy_btn.configure(padx=max(8, int(10 * scale)), pady=max(6, int(8 * scale)))

    heading_label.configure(wraplength=max(220, int(new_width * 0.7)))
    length_label.configure(wraplength=max(220, int(new_width * 0.7)))
    save_check.configure(wraplength=max(240, int(new_width * 0.8)))
    status_label.configure(wraplength=max(260, int(new_width * 0.85)))

root.bind('<Configure>', resize_fonts)
root.after(10, resize_fonts)

root.mainloop()
