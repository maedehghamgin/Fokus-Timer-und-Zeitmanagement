import tkinter as tk

WORK_TIME = 25 * 60
BREAK_TIME = 5 * 60

time_left = WORK_TIME
running = False
mode = "Work"


def update_label():
    minutes = time_left // 60 
    seconds = time_left % 60
    time_label.config(text=f"{minutes:02d}:{seconds:02d}")
    mode_label.config(text=mode)


def countdown():
    global time_left, mode, running

    if running:
        if time_left > 0:
            time_left -= 1
            update_label()
            root.after(1000, countdown)
        else:
            if mode == "Work":
                mode = "Break"
                time_left = BREAK_TIME
            else:
                mode = "Work"
                time_left = WORK_TIME

            update_label()
            root.after(1000, countdown)


def start_timer():
    global running
    if not running:
        running = True
        countdown()


def pause_timer():
    global running
    running = False


def reset_timer():
    global time_left, running, mode
    running = False
    mode = "Work"
    time_left = WORK_TIME
    update_label()


root = tk.Tk()
root.title("Pomodoro Timer")
root.geometry("300x200")

mode_label = tk.Label(root, text="Work", font=("Arial", 16))
mode_label.pack(pady=10)

time_label = tk.Label(root, text="25:00", font=("Arial", 40))
time_label.pack(pady=10)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

start_btn = tk.Button(btn_frame, text="Start", command=start_timer)
start_btn.grid(row=0, column=0, padx=5)

pause_btn = tk.Button(btn_frame, text="Pause", command=pause_timer)
pause_btn.grid(row=0, column=1, padx=5)

reset_btn = tk.Button(btn_frame, text="Reset", command=reset_timer)
reset_btn.grid(row=0, column=2, padx=5)

#update_label()

root.mainloop()


#https://github.com/maedehghamgin/project.git