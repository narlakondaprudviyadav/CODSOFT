import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("To-Do List App")
root.geometry("500x500")
root.config(bg="#f0f4f7")

tasks = []

# ---------------- FUNCTIONS ---------------- #

def update_listbox():
    listbox.delete(0, tk.END)
    for i, t in enumerate(tasks):
        status = "✔ Done" if t["done"] else "Pending"
        listbox.insert(tk.END, f"{i+1}. {t['task']}  --> {status}")

def add_task():
    task = entry.get()
    if task.strip() != "":
        tasks.append({"task": task, "done": False})
        update_listbox()
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Enter a task!")

def mark_done():
    try:
        index = listbox.curselection()[0]
        tasks[index]["done"] = True
        update_listbox()
    except:
        messagebox.showwarning("Warning", "Select a task!")

def edit_task():
    try:
        index = listbox.curselection()[0]
        new_task = entry.get()
        if new_task.strip() != "":
            tasks[index]["task"] = new_task
            update_listbox()
            entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Enter new task!")
    except:
        messagebox.showwarning("Warning", "Select a task!")

def delete_task():
    try:
        index = listbox.curselection()[0]
        tasks.pop(index)
        update_listbox()
    except:
        messagebox.showwarning("Warning", "Select a task!")

def clear_all():
    tasks.clear()
    update_listbox()

# ---------------- UI ---------------- #

title = tk.Label(root, text="📝 My To-Do List", font=("Arial", 20, "bold"), bg="#f0f4f7")
title.pack(pady=10)

frame = tk.Frame(root, bg="#f0f4f7")
frame.pack()

entry = tk.Entry(frame, width=30, font=("Arial", 12))
entry.grid(row=0, column=0, padx=5)

add_btn = tk.Button(frame, text="Add", width=10, bg="#4CAF50", fg="white", command=add_task)
add_btn.grid(row=0, column=1)

listbox = tk.Listbox(root, width=50, height=12, font=("Arial", 11))
listbox.pack(pady=15)

btn_frame = tk.Frame(root, bg="#f0f4f7")
btn_frame.pack()

tk.Button(btn_frame, text="✔ Done", width=12, bg="#2196F3", fg="white", command=mark_done).grid(row=0, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="✏ Edit", width=12, bg="#FFC107", command=edit_task).grid(row=0, column=1, padx=5, pady=5)
tk.Button(btn_frame, text="❌ Delete", width=12, bg="#f44336", fg="white", command=delete_task).grid(row=1, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="🧹 Clear All", width=12, bg="#9E9E9E", fg="white", command=clear_all).grid(row=1, column=1, padx=5, pady=5)

# Footer
footer = tk.Label(root, text="Student Project - ToDo App", bg="#f0f4f7", font=("Arial", 10))
footer.pack(pady=10)

root.mainloop()