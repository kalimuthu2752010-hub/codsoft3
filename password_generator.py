from tkinter import *
from tkinter import ttk, messagebox
import random
import string

# ---------------- MAIN WINDOW ---------------- #

root = Tk()
root.title("Professional Password Generator")
root.geometry("520x650")
root.configure(bg="#1E1E2E")
root.resizable(False, False)

# ---------------- VARIABLES ---------------- #

password_var = StringVar()
length_var = IntVar(value=12)

uppercase_var = BooleanVar(value=True)
lowercase_var = BooleanVar(value=True)
numbers_var = BooleanVar(value=True)
symbols_var = BooleanVar(value=True)

# ---------------- FUNCTIONS ---------------- #

def generate_password():
    characters = ""

    if uppercase_var.get():
        characters += string.ascii_uppercase

    if lowercase_var.get():
        characters += string.ascii_lowercase

    if numbers_var.get():
        characters += string.digits

    if symbols_var.get():
        characters += "!@#$%^&*()-_=+[]{}?/"

    if characters == "":
        messagebox.showwarning(
            "Warning",
            "Please select at least one character type."
        )
        return

    length = length_var.get()

    password = "".join(random.choice(characters) for _ in range(length))

    password_var.set(password)


def copy_password():
    if password_var.get() == "":
        messagebox.showinfo("Info", "Generate a password first.")
        return

    root.clipboard_clear()
    root.clipboard_append(password_var.get())
    root.update()

    messagebox.showinfo(
        "Copied",
        "Password copied to clipboard."
    )


def clear_all():
    password_var.set("")
    length_var.set(12)

    uppercase_var.set(True)
    lowercase_var.set(True)
    numbers_var.set(True)
    symbols_var.set(True)

    # ---------------- TITLE ---------------- #

Label(
    root,
    text="🔐 Password Generator",
    font=("Segoe UI", 22, "bold"),
    fg="white",
    bg="#1E1E2E"
).pack(pady=20)

# ---------------- PASSWORD DISPLAY ---------------- #

Entry(
    root,
    textvariable=password_var,
    font=("Consolas", 18),
    justify="center",
    bd=0,
    bg="#2A2A3B",
    fg="#00FF99",
    width=28
).pack(ipady=12)

# ---------------- PASSWORD LENGTH ---------------- #

Label(
    root,
    text="Password Length",
    font=("Segoe UI", 12, "bold"),
    bg="#1E1E2E",
    fg="white"
).pack(pady=(25,5))

Spinbox(
    root,
    from_=4,
    to=50,
    textvariable=length_var,
    font=("Segoe UI",12),
    justify="center",
    width=8
).pack()

# ---------------- OPTIONS ---------------- #

Label(
    root,
    text="Select Character Types",
    font=("Segoe UI",12,"bold"),
    bg="#1E1E2E",
    fg="white"
).pack(pady=(25,10))

Checkbutton(
    root,
    text="Uppercase (A-Z)",
    variable=uppercase_var,
    bg="#1E1E2E",
    fg="white",
    selectcolor="#1E1E2E",
    activebackground="#1E1E2E"
).pack(anchor="w", padx=120)

Checkbutton(
    root,
    text="Lowercase (a-z)",
    variable=lowercase_var,
    bg="#1E1E2E",
    fg="white",
    selectcolor="#1E1E2E",
    activebackground="#1E1E2E"
).pack(anchor="w", padx=120)

Checkbutton(
    root,
    text="Numbers (0-9)",
    variable=numbers_var,
    bg="#1E1E2E",
    fg="white",
    selectcolor="#1E1E2E",
    activebackground="#1E1E2E"
).pack(anchor="w", padx=120)

Checkbutton(
    root,
    text="Symbols (!@#$)",
    variable=symbols_var,
    bg="#1E1E2E",
    fg="white",
    selectcolor="#1E1E2E",
    activebackground="#1E1E2E"
).pack(anchor="w", padx=120)

# ---------------- BUTTONS ---------------- #

Button(
    root,
    text="Generate Password",
    font=("Segoe UI", 13, "bold"),
    bg="#00C853",
    fg="white",
    activebackground="#00A843",
    bd=0,
    width=22,
    command=generate_password
).pack(pady=25)

Button(
    root,
    text="Copy Password",
    font=("Segoe UI", 12),
    bg="#1976D2",
    fg="white",
    activebackground="#1565C0",
    bd=0,
    width=22,
    command=copy_password
).pack(pady=8)

Button(
    root,
    text="Clear",
    font=("Segoe UI", 12),
    bg="#E53935",
    fg="white",
    activebackground="#C62828",
    bd=0,
    width=22,
    command=clear_all
).pack(pady=8)

# ---------------- FOOTER ---------------- #

Label(
    root,
    text="Developed by Kalaiselvi S",
    font=("Segoe UI", 10),
    fg="#BBBBBB",
    bg="#1E1E2E"
).pack(side="bottom", pady=15)





# ---------------- RUN APPLICATION ---------------- #

root.mainloop()