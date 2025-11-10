import tkinter as tk
from tkinter import messagebox
tasks = []

def add_task():
    task = entry.get().strip()
    if not task:
        messagebox.showwarning("Empty", "Please enter a task!")
        return

    var = tk.BooleanVar()
    cb = tk.Checkbutton(list_frame, text=task, variable=var, anchor="w")
    cb.pack(fill="x", padx=5, pady=2)

    tasks.append((task, var))
    entry.delete(0, tk.END)

def delete_task():
    for widget in list_frame.winfo_children():
        if isinstance(widget, tk.Checkbutton):
            var = widget.cget("variable")
            # get the real variable object
            real_var = widget._root().getvar(var)
            if real_var == '1':  # checked
                widget.destroy()
    # rebuild tasks list
    tasks[:] = [(cb.cget("text"), tk.BooleanVar()) for cb in list_frame.winfo_children()]

def clear_all():
    if messagebox.askyesno("Clear All", "Delete all tasks?"):
        for widget in list_frame.winfo_children():
            widget.destroy()
        tasks.clear()

# --- UI setup ---
root = tk.Tk()
root.title("To-Do List with Checkboxes")
root.geometry("300x400")

tk.Label(root, text="My To-Do List", font=("Arial", 16, "bold")).pack(pady=10)
entry = tk.Entry(root, width=25, font=("Arial", 12))
entry.pack(pady=5)
tk.Button(root, text="Add Task", command=add_task).pack(pady=5)

# Frame to hold checkboxes
list_frame = tk.Frame(root)
list_frame.pack(pady=10, fill="both", expand=True)

tk.Button(root, text="Delete Checked", command=delete_task).pack(pady=5)
tk.Button(root, text="Clear All", command=clear_all).pack(pady=5)

root.mainloop()
