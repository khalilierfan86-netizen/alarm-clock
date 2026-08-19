import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# ---------------- Variables ----------------
alarm_time = None

# ---------------- Functions ----------------

def get_current_time():
    current_time = datetime.now()

    time_label.config(
        text=current_time.strftime("%H:%M:%S")
    )

    compare_alarm(current_time)

    window.after(1000, get_current_time)


def set_alarm():
    global alarm_time

    try:
        hour = int(hour_entry.get())
        minute = int(minute_entry.get())

        if not 0 <= hour <= 23 or not 0 <= minute <= 59:
            raise ValueError

        now = datetime.now()

        alarm_time = now.replace(
            hour=hour,
            minute=minute,
            second=0,
            microsecond=0
        )

        alarm_label.config(
            text=f"Alarm: {alarm_time.strftime('%H:%M')}"
        )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter a valid time!"
        )


def cancel_alarm():
    global alarm_time

    alarm_time = None

    alarm_label.config(
        text="No alarm set"
    )


def compare_alarm(current_time):
    global alarm_time

    if alarm_time is not None and current_time >= alarm_time:

        messagebox.showinfo(
            "Alarm",
            "⏰ Time's up!"
        )

        alarm_time = None

        alarm_label.config(
            text="No alarm set"
        )


# ---------------- Window ----------------

window = tk.Tk()

window.title("Alarm Clock")
window.geometry("400x300")
window.resizable(False, False)
window.configure(bg="#1e1e1e")


# ---------------- Title ----------------

title_label = tk.Label(
    window,
    text="Alarm Clock",
    font=("Arial", 24, "bold"),
    bg="#1e1e1e",
    fg="white"
)

title_label.pack(pady=(20, 10))


# ---------------- Current Time ----------------

time_label = tk.Label(
    window,
    text="00:00:00",
    font=("Arial", 35, "bold"),
    bg="#1e1e1e",
    fg="#00d9ff"
)

time_label.pack(pady=5)


# ---------------- Alarm Input ----------------

input_frame = tk.Frame(
    window,
    bg="#1e1e1e"
)

input_frame.pack(pady=15)


tk.Label(
    input_frame,
    text="Hour",
    font=("Arial", 11),
    bg="#1e1e1e",
    fg="white"
).grid(row=0, column=0, padx=5)


hour_entry = tk.Entry(
    input_frame,
    width=5,
    font=("Arial", 14),
    justify="center"
)

hour_entry.grid(row=1, column=0, padx=5)


tk.Label(
    input_frame,
    text="Minute",
    font=("Arial", 11),
    bg="#1e1e1e",
    fg="white"
).grid(row=0, column=1, padx=5)


minute_entry = tk.Entry(
    input_frame,
    width=5,
    font=("Arial", 14),
    justify="center"
)

minute_entry.grid(row=1, column=1, padx=5)


# ---------------- Buttons ----------------

button_frame = tk.Frame(
    window,
    bg="#1e1e1e"
)

button_frame.pack(pady=10)


tk.Button(
    button_frame,
    text="Set Alarm",
    command=set_alarm,
    width=12,
    font=("Arial", 10, "bold"),
    bg="#00a8cc",
    fg="white"
).grid(row=0, column=0, padx=5)


tk.Button(
    button_frame,
    text="Cancel",
    command=cancel_alarm,
    width=12,
    font=("Arial", 10, "bold"),
    bg="#444444",
    fg="white"
).grid(row=0, column=1, padx=5)


# ---------------- Alarm Status ----------------

alarm_label = tk.Label(
    window,
    text="No alarm set",
    font=("Arial", 12),
    bg="#1e1e1e",
    fg="#aaaaaa"
)

alarm_label.pack(pady=10)


# ---------------- Run ----------------

get_current_time()

window.mainloop()