import re 
import tkinter as tk 
from tkinter import messagebox 
def check_password_strength(password):
    length_ok = len (password) >= 8 
    has_upper = re.search(r"[A-Z]", password) 
    has_lower = re.search(r"[a-z]", password) 
    has_digit = re.search(r"[0-9]", password) 
    has_special = re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password) 
    score = sum([length_ok, bool(has_upper), bool(has_lower), bool(has_digit), bool(has_special)]) 
    if score <= 2: 
        return "Weak Password" 
    elif score in (3, 4): 
        return "Medium Password" 
    else: 
        return "Strong Password" 
def on_check(): 
    pwd = entry.get() 
    if not pwd: 
        messagebox.showwarning ("Input Error", "Please enter a password!") 
    else: 
        result = check_password_strength(pwd) 
        messagebox.showinfo ("Password Strength", f"Your password is: {result}")
# GUI Setup 
root = tk.Tk() 
root.title("Password Strength Checker") 
root.geometry("350x150") 
label = tk.Label(root, text="Enter Password:") 
label.pack(pady=10) 
entry = tk.Entry(root, show="*", width=30) 
entry.pack() 
button = tk.Button(root, text="Check Strength", command=on_check) 
button.pack(pady=10) 
root.mainloop() 