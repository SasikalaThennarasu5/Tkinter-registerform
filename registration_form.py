import tkinter as tk
from tkinter import messagebox
import re

# --- Function to validate email ---
def validate_email(email):
    """Check if the email address is in correct format"""
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email)

# --- Function to handle submission ---
def submit_form():
    name = entry_name.get().strip()
    email = entry_email.get().strip()
    password = entry_password.get().strip()

    # Validation checks
    if name == "" or email == "" or password == "":
        messagebox.showwarning("Input Error", "All fields are required!")
    elif not validate_email(email):
        messagebox.showerror("Invalid Email", "Please enter a valid email address!")
    else:
        messagebox.showinfo("Success", f"Registration Successful!\n\nWelcome, {name} 🎉")
        # Clear fields after successful registration
        entry_name.delete(0, tk.END)
        entry_email.delete(0, tk.END)
        entry_password.delete(0, tk.END)

# --- Main window setup ---
root = tk.Tk()
root.title("Registration Form")
root.geometry("400x300")
root.config(bg="#f0f0f0")

# Optional: add icon (place an .ico file in same folder and uncomment)
# root.iconbitmap("app_icon.ico")

# --- Title Label ---
label_title = tk.Label(root, text="User Registration", font=("Arial", 16, "bold"),
                       fg="#0056B3", bg="#f0f0f0")
label_title.grid(row=0, column=0, columnspan=2, pady=15)

# --- Name Field ---
label_name = tk.Label(root, text="Name:", font=("Arial", 12), bg="#f0f0f0")
label_name.grid(row=1, column=0, sticky="w", padx=20, pady=5)
entry_name = tk.Entry(root, width=30, font=("Arial", 12))
entry_name.grid(row=1, column=1, pady=5)

# --- Email Field ---
label_email = tk.Label(root, text="Email:", font=("Arial", 12), bg="#f0f0f0")
label_email.grid(row=2, column=0, sticky="w", padx=20, pady=5)
entry_email = tk.Entry(root, width=30, font=("Arial", 12))
entry_email.grid(row=2, column=1, pady=5)

# --- Password Field ---
label_password = tk.Label(root, text="Password:", font=("Arial", 12), bg="#f0f0f0")
label_password.grid(row=3, column=0, sticky="w", padx=20, pady=5)
entry_password = tk.Entry(root, width=30, show="*", font=("Arial", 12))
entry_password.grid(row=3, column=1, pady=5)

# --- Submit Button ---
btn_submit = tk.Button(root, text="Register", command=submit_form, bg="#0056B3",
                       fg="white", font=("Arial", 12, "bold"), width=12)
btn_submit.grid(row=4, column=0, columnspan=2, pady=20)

# Run the main loop
root.mainloop()
