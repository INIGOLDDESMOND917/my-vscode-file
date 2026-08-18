#a=["ini","ife"]
#a.append("desmond")
#print (a)

#B=[1,2,3,4,5,6,7,8,9,10]
#sum=0
#for ini in B:
 #if ini % 2 == 0:
  #sum=sum+ini
  #print(sum)

#a={"apple","banana"}
#d=[]
#for x in a:
#    d.append(x)
#for i in d:
    #print(i)

#a = {"apple", "banana"}
#d = []
#for x in a:
#    d.append(x)
#for i in d:
#    if i[1] == "a": 
        #print(i)
try:
    def even_num(b):
        sum = 0
        for n in b:
            if n % 2 == 0:
                sum += n
                print(sum)
    even_num(range(1, 11))
except Exception:
    print("something went wrong")


import tkinter as tk
from PIL import Image, ImageTk

# -------- SETTINGS --------
WARNING_TIME = 10
paused = False
current_time = 0
blink_state = True

# -------- FUNCTIONS --------

def parse_time(text):
    if ":" in text:
        mins, secs = map(int, text.split(":"))
        return mins * 60 + secs
    return int(text)

def start_timer():
    global current_time, paused
    try:
        current_time = parse_time(entry.get())
        paused = False
        show_timer_screen()
        countdown()
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Use 60 or 1:00")

def countdown():
    global current_time

    if paused:
        return

    if current_time >= 0:
        mins, secs = divmod(current_time, 60)
        timer_label.config(text=f"{mins:02}:{secs:02}")

        if current_time <= WARNING_TIME and current_time != 0:
            blink_warning()
        else:
            warning_label.config(text="", fg="yellow")

        current_time -= 1
        root.after(1000, countdown)
    else:
        fade_to_green()
        show_end_screen()

def blink_warning():
    global blink_state
    if blink_state:
        warning_label.config(text="⚠ WARNING: Time is almost up", fg="red")
    else:
        warning_label.config(text="", fg="yellow")

    blink_state = not blink_state
    root.after(500, blink_warning)

def fade_to_green(step=0):
    if step > 20:
        return
    green_value = int(255 * (step / 20))
    color = f'#00{green_value:02x}00'
    root.configure(bg=color)
    root.after(50, fade_to_green, step + 1)

def pause_resume():
    global paused
    paused = not paused
    if not paused:
        countdown()

def reset_app(event=None):
    global paused
    paused = False
    root.configure(bg="black")
    show_input_screen()

# -------- SCREEN SWITCH --------

def show_input_screen():
    root.attributes("-fullscreen", False)
    timer_frame.pack_forget()
    end_frame.pack_forget()
    input_frame.pack(expand=True)

def show_timer_screen():
    root.attributes("-fullscreen", True)
    input_frame.pack_forget()
    end_frame.pack_forget()
    timer_frame.pack(expand=True, fill="both")

def show_end_screen():
    timer_frame.pack_forget()
    input_frame.pack_forget()
    end_frame.pack(expand=True, fill="both")

# -------- UI --------

root = tk.Tk()
root.title("Ultimate Timer")
root.configure(bg="black")

root.bind("<Escape>", reset_app)

# -------- INPUT --------
input_frame = tk.Frame(root, bg="black")

entry = tk.Entry(input_frame, font=("Arial", 20), justify="center")
entry.pack(pady=20)

hint = tk.Label(input_frame, text="Enter seconds or MM:SS (e.g. 90 or 1:30)",
                fg="white", bg="black")
hint.pack()

start_btn = tk.Button(input_frame, text="Start Timer", font=("Arial", 14), command=start_timer)
start_btn.pack(pady=10)

# -------- TIMER --------
timer_frame = tk.Frame(root, bg="black")

timer_label = tk.Label(timer_frame, text="00:00",
                       font=("Arial", 90), fg="white", bg="black")
timer_label.pack(expand=True)

warning_label = tk.Label(timer_frame, text="",
                         font=("Arial", 30), bg="black")
warning_label.pack()

controls = tk.Frame(timer_frame, bg="black")
controls.pack(pady=20)

tk.Button(controls, text="Pause/Resume", command=pause_resume).pack(side="left", padx=10)
tk.Button(controls, text="Reset", command=reset_app).pack(side="left", padx=10)

# -------- END SCREEN --------
end_frame = tk.Frame(root, bg="green")

end_label = tk.Label(end_frame, text="TIME'S UP",
                     font=("Arial", 80), fg="white", bg="red")
end_label.pack(pady=20)

# -------- REAL IMAGE (OPTIONAL) --------
# Put your image file in same folder and name it "stop.png"
try:
    img = Image.open("stop.png")
    img = img.resize((300, 300))
    img = ImageTk.PhotoImage(img)

    img_label = tk.Label(end_frame, image=img, bg="green")
    img_label.pack()
except:
    # fallback stick figure
    canvas = tk.Canvas(end_frame, width=300, height=200,
                       bg="green", highlightthickness=0)
    canvas.pack()

    canvas.create_oval(130, 20, 170, 60, fill="black")
    canvas.create_line(150, 60, 150, 120, width=3)
    canvas.create_line(150, 80, 110, 100, width=3)
    canvas.create_line(150, 80, 190, 100, width=3)
    canvas.create_line(150, 120, 120, 160, width=3)
    canvas.create_line(150, 120, 180, 160, width=3)

    canvas.create_rectangle(190, 90, 240, 140, fill="red")
    canvas.create_text(215, 115, text="STOP", fill="white")

# -------- START --------
show_input_screen()
root.mainloop()



