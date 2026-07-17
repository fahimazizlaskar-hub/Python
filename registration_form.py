# ==========================================
# PROJECT - REGISTRATION FORM
# File Name: registration_form.py
# Author: Fahim Aziz Laskar
# ==========================================

import tkinter as tk
from tkinter import messagebox

# -----------------------------
# Function
# -----------------------------
def register():

    name = name_entry.get()
    age = age_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()
    gender = gender_var.get()

    if name == "" or age == "" or email == "" or phone == "":
        messagebox.showerror("Error", "Please fill all fields.")
        return

    info = f"""
Registration Successful!

Name : {name}
Age : {age}
Email : {email}
Phone : {phone}
Gender : {gender}
"""

    messagebox.showinfo("Success", info)

    print(info)

    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)

# -----------------------------
# Main Window
# -----------------------------

root = tk.Tk()
root.title("Registration Form")
root.geometry("400x450")

# -----------------------------
# Heading
# -----------------------------

heading = tk.Label(
    root,
    text="Student Registration Form",
    font=("Arial", 18, "bold")
)

heading.pack(pady=15)

# -----------------------------
# Name
# -----------------------------

tk.Label(root, text="Full Name").pack()

name_entry = tk.Entry(root, width=35)
name_entry.pack(pady=5)

# -----------------------------
# Age
# -----------------------------

tk.Label(root, text="Age").pack()

age_entry = tk.Entry(root, width=35)
age_entry.pack(pady=5)

# -----------------------------
# Email
# -----------------------------

tk.Label(root, text="Email").pack()

email_entry = tk.Entry(root, width=35)
email_entry.pack(pady=5)

# -----------------------------
# Phone
# -----------------------------

tk.Label(root, text="Phone Number").pack()

phone_entry = tk.Entry(root, width=35)
phone_entry.pack(pady=5)

# -----------------------------
# Gender
# -----------------------------

tk.Label(root, text="Gender").pack()

gender_var = tk.StringVar()
gender_var.set("Male")

tk.Radiobutton(root, text="Male", variable=gender_var, value="Male").pack()

tk.Radiobutton(root, text="Female", variable=gender_var, value="Female").pack()

# -----------------------------
# Button
# -----------------------------

register_button = tk.Button(
    root,
    text="Register",
    width=20,
    command=register
)

register_button.pack(pady=20)

root.mainloop()
