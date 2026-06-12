# Файл: app.py
import tkinter as tk
from logic import Scooter

scooter = Scooter()

def update_ui():
    status_text = "В аренде 🛴" if scooter.is_rented else "Свободен 🅿️"
    lbl_status.config(text=f"Статус: {status_text}")
    lbl_balance.config(text=f"Баланс: {scooter.balance} руб.")
    lbl_battery.config(text=f"Батарея: {scooter.battery}%")

def on_unlock():
    msg = scooter.unlock()
    lbl_msg.config(text=msg, fg="blue")
    update_ui()

def on_ride():
    try:
        mins = int(entry_mins.get())
        if mins > 0:
            msg = scooter.ride(mins)
            lbl_msg.config(text=msg, fg="purple")
            entry_mins.delete(0, tk.END)
        else:

            lbl_msg.config(text = scooter.balance)
    except ValueError:
        lbl_msg.config(text="Введите число минут!", fg="red")
    update_ui()

def on_end_rent():
    msg = scooter.end_rent()
    lbl_msg.config(text=msg, fg="green")
    update_ui()

# --- Интерфейс ---
root = tk.Tk()
root.title("Шеринг Самокатов")
root.geometry("300x350")
root.config(padx=20, pady=10)

lbl_status = tk.Label(root, font=("Arial", 12, "bold"))
lbl_status.pack(pady=5)

lbl_balance = tk.Label(root, font=("Arial", 12), fg="green")
lbl_balance.pack()

lbl_battery = tk.Label(root, font=("Arial", 12), fg="orange")
lbl_battery.pack()

tk.Label(root, text="----------------------").pack()

tk.Button(root, text="🔓 Разблокировать (50 руб)", command=on_unlock, bg="lightyellow").pack(pady=5, fill=tk.X)

tk.Label(root, text="Минут в пути:").pack(pady=5)
entry_mins = tk.Entry(root, font=("Arial", 12), width=10)
entry_mins.pack()
tk.Button(root, text="🚀 Поехать (5 руб/мин)", command=on_ride, bg="lightblue").pack(pady=5, fill=tk.X)

tk.Button(root, text="🔒 Завершить аренду", command=on_end_rent, bg="lightcoral").pack(pady=15, fill=tk.X)

lbl_msg = tk.Label(root, text="Добро пожаловать!", wraplength=250)
lbl_msg.pack(pady=10)

update_ui()
root.mainloop()