import tkinter as tk
WARNING_TIME = 10
time_left = 0
paused = False
def start():
    global time_left, paused
    try:
        t = entry.get()
        if ":" in t:
            m, s = map(int, t.split(":"))
            time_left = m*60 + s
        else:
            time_left = int(t)
        paused = False
        show_timer()
        run()
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Use 60 or 1:00")
def run():
    global time_left
    if paused:
        return
    if time_left >= 0:
        m, s = divmod(time_left, 60)
        label.config(text=f"{m:02}:{s:02}")
        if time_left <= WARNING_TIME and time_left != 0:
            warn.config(text="⚠ TIME LOW", fg="red")
        else:
            warn.config(text="")
        time_left -= 1
        root.after(1000, run)
    else:
        show_end()
def pause():
    global paused
    paused = not paused
    if not paused:
        run()
def reset(e=None):
    global paused
    paused = False
    root.config(bg="black")
    show_input()
def show_input():
    root.attributes("-fullscreen", False)
    timer_frame.pack_forget()
    end_frame.pack_forget()
    input_frame.pack(expand=True)
def show_timer():
    root.attributes("-fullscreen", True)
    input_frame.pack_forget()
    end_frame.pack_forget()
    timer_frame.pack(expand=True, fill="both")
def show_end():
    timer_frame.pack_forget()
    input_frame.pack_forget()
    end_frame.pack(expand=True, fill="both")
root = tk.Tk()
root.configure(bg="black")
root.bind("<Escape>", reset)
input_frame = tk.Frame(root, bg="black")
entry = tk.Entry(input_frame, font=("Arial", 20), justify="center")
entry.pack(pady=20)
tk.Button(input_frame, text="Start", command=start).pack()
timer_frame = tk.Frame(root, bg="black")
label = tk.Label(timer_frame, font=("Arial", 90), fg="white", bg="black")
label.pack(expand=True)
warn = tk.Label(timer_frame, font=("Arial", 25), bg="black")
warn.pack()
tk.Button(timer_frame, text="Pause", command=pause).pack()
end_frame = tk.Frame(root, bg="red")
tk.Label(end_frame, text="TIME'S UP", font=("Arial", 60), fg="white", bg="red").pack(expand=True)
show_input()
root.mainloop()