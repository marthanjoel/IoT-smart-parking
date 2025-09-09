import tkinter as tk

# ----- CONFIG -----
TOTAL_SLOTS = 5
occupied_slots = [1, 3]  # demo: slots 1 and 3 are occupied

# ----- FUNCTIONS -----
def refresh_slots():
    for i in range(TOTAL_SLOTS):
        if i + 1 in occupied_slots:
            slot_labels[i].config(text=f"Slot {i+1}: Occupied", bg="red", fg="white")
        else:
            slot_labels[i].config(text=f"Slot {i+1}: Available", bg="green", fg="white")

# ----- TK UI -----
root = tk.Tk()
root.title("Smart Car Parking")
root.geometry("500x400")
root.configure(bg="lightblue")

title = tk.Label(root, text="Smart Car Parking System", font=("Arial", 20, "bold"), bg="lightblue", fg="darkblue")
title.pack(pady=20)

slot_labels = []
for i in range(TOTAL_SLOTS):
    lbl = tk.Label(root, text="", font=("Arial", 16), width=25, height=2)
    lbl.pack(pady=5)
    slot_labels.append(lbl)

refresh_btn = tk.Button(root, text="Refresh Slots", command=refresh_slots, font=("Arial", 14))
refresh_btn.pack(pady=20)

refresh_slots()  # initial update
root.mainloop()

