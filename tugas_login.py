import tkinter as tk
from tkinter import messagebox as msb

root = tk.Tk()
root.title('Login User')
root.geometry('300x200')
root.configure(bg="#EDFFF0")

username_label = tk.Label(text='Username', font=("Poppins", 10), bg="#EDFFF0").grid(row=0)
password_label = tk.Label(text='Password', font=("Poppins", 10), bg="#EDFFF0").grid(row=1)
error_label = tk.Label(root, text="", fg="red")

username = username_entry = tk.Entry(root)
password = password_entry = tk.Entry(root, show="*")

username.grid(row=0, column=1)
password.grid(row=1, column=1)
error_label.grid(row=4, column=1)

def validasi_login():
    try:
        username = str(username_entry.get())
        password = int(password_entry.get())
        if username == "admin" and password == 12345:
            msb.showinfo("Login Berhasil", "Selamat Datang Admin!")
            error_label.config(text="")
        else:
            msb.showerror("Login Gagal", "Password atau Username Salah")
            error_label.config(text="")
    except ValueError:
        error_label.config(text="Username harus huruf dan password harus angka")
    
btn_login = tk.Button(root, text='login', command=validasi_login, bg = "#AEDEFC")
btn_login.grid(row=3, column=1, sticky=tk.W, pady=4)

root.mainloop()