import tkinter as tk
from tkinter import messagebox


def calculate_flames_single_step():

    name1 = name1_entry.get().lower().replace(" ", "")
    name2 = name2_entry.get().lower().replace(" ", "")

    if not name1 or not name2:
        messagebox.showerror("Error", "Please enter both names.")
        return

    flames = ["F", "L", "A", "M", "E", "S"]

    temp_name1 = list(name1)
    temp_name2 = list(name2)

    for ch in name1:
        if ch in temp_name2:
            try:
                temp_name1.remove(ch)
                temp_name2.remove(ch)
            except ValueError:
                pass

    count = len(temp_name1) + len(temp_name2)

    if count == 0:
        result_text.set("INVALID! Both names share all letters.")
        return

    position = (count % len(flames))

    if position == 0:
        result_ch = flames[-1]
    else:
        result_ch = flames[position - 1]

    if result_ch == "F":
        full_result = "Friends"
    elif result_ch == "L":
        full_result = "Lovers"
    elif result_ch == "A":
        full_result = "Affection"
    elif result_ch == "M":
        full_result = "Marriage"
    elif result_ch == "E":
        full_result = "Enemies"
    elif result_ch == "S":
        full_result = "Soulmates"
    else:
        full_result = "Error in calculation"

    result_text.set(f"Remaining Count: {count}\nCompatibility Test Result: {result_ch} ({full_result})")

root = tk.Tk()
root.geometry("470x470")
root.title("FLAMES Compatibility Test")
root.config(background="#F3E5AB")

title_label = tk.Label(root,
                       text="F.L.A.M.E.S",
                       font=("Comic Sans MS", 24, "bold"),
                       fg="red",
                       bg="#F3E5AB")
title_label.grid(row=0, column=0, columnspan=3, pady=10)

name1_label_text = tk.StringVar(value="Enter first name:")
name2_label_text = tk.StringVar(value="Enter second name:")
result_text = tk.StringVar()
result_text.set("Enter names and click 'Test' to begin.")

name1_label = tk.Label(root,
                       textvariable=name1_label_text,
                       font=("Arial", 12, "bold"),
                       fg="white", bg="black")
name1_label.grid(row=1, column=0, padx=15, pady=10, sticky="w")

name1_entry = tk.Entry(root, width=30, font=("Comic Sans MS,", 10, "bold"))
name1_entry.grid(row=2, column=1, padx=10, pady=5)


name2_label = tk.Label(root,
                       textvariable=name2_label_text,
                       font=("Arial", 12, "bold"),
                       fg="white",
                       bg="black")
name2_label.grid(row=3, column=0, padx=10, pady=5, sticky="w")

name2_entry = tk.Entry(root, width=30, font=("Comic Sans MS,", 10, "bold"))
name2_entry.grid(row=4, column=1, padx=10, pady=5)

def clear_names(entry_widget):
    entry_widget.delete(0, tk.END)

test_button = tk.Button(root, text="Test Compatibility", command=calculate_flames_single_step, width=25,
                        bg="#ccebff")  # light blue color
test_button.grid(row=5, column=0, columnspan=3, pady=5)

clear1_button = tk.Button(root, text="Clear", command=lambda: clear_names(name1_entry))
clear1_button.grid(row=2, column=2, padx=5, pady=5)

clear2_button = tk.Button(root, text="Clear", command=lambda: clear_names(name2_entry))
clear2_button.grid(row=4, column=2, padx=5, pady=5)


result_label = tk.Label(root,
                        textvariable=result_text,
                        justify=tk.CENTER,
                        fg="#FFD700",
                        bg="#000000",
                        font=('Comic Sans MS', 16, 'bold'))
result_label.grid(row=6, column=0, columnspan=3, padx=10, pady=15)

def reset_all():
    name1_entry.delete(0, tk.END)
    name2_entry.delete(0, tk.END)
    result_text.set("Enter names and click 'Test' to begin.")

reset_button = tk.Button(root,
                         text="Reset",
                         command=reset_all,
                         width=20,
                         bg="#ffcccc")
reset_button.grid(row=7, column=0, columnspan=3, pady=10)


root.mainloop()