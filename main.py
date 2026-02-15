import tkinter as tk
from tkinter import filedialog, messagebox
from encryptor import encrypt_file, decrypt_file

def select_file():
    file_path = filedialog.askopenfilename()
    entry_file.delete(0, tk.END)
    entry_file.insert(0, file_path)

def encrypt():
    file = entry_file.get()
    password = entry_password.get()

    if file and password:
        encrypt_file(file, password)
        messagebox.showinfo("Success", "File Encrypted")

def decrypt():
    file = entry_file.get()
    password = entry_password.get()

    if file and password:
        try:
            decrypt_file(file, password)
            messagebox.showinfo("Success", "File Decrypted")
        except:
            messagebox.showerror("Error", "Wrong Password or File")

# GUI
root = tk.Tk()
root.title("Smart File Encryption Tool")
root.geometry("400x200")

tk.Label(root, text="File").pack()
entry_file = tk.Entry(root, width=40)
entry_file.pack()

tk.Button(root, text="Browse", command=select_file).pack()

tk.Label(root, text="Password").pack()
entry_password = tk.Entry(root, show="*", width=40)
entry_password.pack()

tk.Button(root, text="Encrypt", command=encrypt).pack(pady=5)
tk.Button(root, text="Decrypt", command=decrypt).pack(pady=5)

root.mainloop()
