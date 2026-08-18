import tkinter as tk
from PIL import Image, ImageTk
import pyttsx3
import time
import math

# -------- SETTINGS --------
WARNING_TIME = 60
current_time = 0
display_name = ""
next_name = ""
blink_state = True
warning_job = None
timer_job = None
logo_angle = 0
logo_job = None
live_mode = False
is_paused = False

# -------- VOICE --------
try:
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
except:
    engine = None

def speak(text):
    if engine:
        engine.say(text)
        engine.runAndWait()

# -------- BEEP --------
def alarm_beep(times=3):
    if times <= 0:
        speak(f"Next program is {next_name}")
        return
    try:
        import winsound
        winsound.Beep(1200, 400)
    except:
        pass
    root.after(500, alarm_beep, times - 1)

# -------- PARSE TIME --------
def parse_time(text):
    if ":" in text:
        parts = text.split(":")
        mins, secs = map(int, parts)
        return mins * 60 + secs
    return int(text)

# -------- START / TOGGLE --------
def start_timer():
    global current_time, display_name, next_name, live_mode, is_paused

    try:
        reset_all()
        live_mode = False
        is_paused = False
        
        show_controls()
        name_label.pack(pady=(0, 2))
        warning_label.pack(pady=2)
        
        pause_btn.config(text="PAUSE")

        val = entry.get()
        current_time = parse_time(val)

        display_name = custom_entry.get() if selected_person.get() == "Custom" else selected_person.get()
        next_name = next_entry.get() or "Next Program"

        show_timer_screen()
        start_logo_animation()
        countdown()

    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Use 60 or 1:00")

def toggle_pause():
    global is_paused
    if live_mode: return
    
    is_paused = not is_paused
    if is_paused:
        pause_btn.config(text="RESUME")
    else:
        pause_btn.config(text="PAUSE")
        countdown()

# -------- LIVE TIME MODE --------
def start_live_time():
    global live_mode
    reset_all()
    live_mode = True
    
    hide_controls()
    name_label.pack_forget()
    warning_label.pack_forget()
    next_program_label.pack_forget()
    
    timer_label.config(font=("Arial", 280, "bold")) 
    
    show_timer_screen()
    start_logo_animation()
    update_live_time()

def update_live_time():
    if not live_mode: return
    now = time.strftime("%H:%M")
    timer_label.config(text=now)
    root.after(1000, update_live_time)

# -------- COUNTDOWN --------
def countdown():
    global current_time, timer_job

    if live_mode or is_paused:
        return

    timer_label.config(font=("Arial", 250, "bold"))
    
    mins, secs = divmod(current_time, 60)
    timer_label.config(text=f"{mins:02}:{secs:02}")
    name_label.config(text=display_name)

    if current_time <= WARNING_TIME and current_time > 0:
        if warning_job is None: start_warning()
        next_program_label.pack(pady=2)
        next_program_label.config(text=f"👉 NEXT: {next_name}")
    else:
        stop_warning()
        next_program_label.config(text="")

    if current_time > 0:
        current_time -= 1
        timer_job = root.after(1000, countdown)
    else:
        end_sequence()

# -------- WARNING --------
def start_warning():
    blink_warning()

def blink_warning():
    global blink_state, warning_job
    warning_label.config(text="⚠ TIME IS ALMOST UP" if blink_state else "", fg="red")
    blink_state = not blink_state
    warning_job = root.after(500, blink_warning)

def stop_warning():
    global warning_job
    if warning_job:
        root.after_cancel(warning_job)
        warning_job = None
    warning_label.config(text="")

# -------- END --------
def end_sequence():
    show_end_screen()
    reset_all()
    root.after(300, show_end_screen_content)
    root.after(1200, lambda: alarm_beep(3))

def show_end_screen_content():
    for widget in end_frame.winfo_children(): widget.destroy()
    tk.Label(end_frame, text="TIME IS UP", font=("Arial", 80, "bold"), fg="white", bg="red").pack(pady=20)
    try:
        img = Image.open("stop.png").resize((350, 350))
        photo = ImageTk.PhotoImage(img)
        end_frame.image = photo
        tk.Label(end_frame, image=photo, bg="red").pack()
    except:
        tk.Label(end_frame, text="STOP", font=("Arial", 80, "bold"), fg="white", bg="red").pack()

# -------- 3D COIN ROLL ANIMATION --------
def start_logo_animation():
    animate_logo()

def animate_logo():
    global logo_angle, logo_job
    logo_angle = (logo_angle + 10) % 360
    try:
        radians = math.radians(logo_angle)
        width_factor = abs(math.cos(radians))
        new_w = int(130 * width_factor)
        if new_w < 1: new_w = 1 
        resized = original_logo.resize((new_w, 130), Image.Resampling.LANCZOS)
        if 90 < logo_angle < 270:
            resized = resized.transpose(Image.FLIP_LEFT_RIGHT)
        photo = ImageTk.PhotoImage(resized)
        logo_label.config(image=photo)
        logo_label.image = photo
        logo_label.place(relx=0.98, rely=0.02, anchor="ne")
    except:
        pass
    logo_job = root.after(40, animate_logo)

# -------- RESET / SCREENS --------
def hide_controls():
    exit_btn.place_forget()
    pause_btn.place_forget()

def show_controls():
    # Buttons stay at the bottom
    exit_btn.place(relx=0.05, rely=0.92, anchor="sw")
    pause_btn.place(relx=0.95, rely=0.92, anchor="se")

def reset_all():
    global warning_job, timer_job, logo_job, current_time, live_mode, is_paused
    live_mode = False
    is_paused = False
    if warning_job: root.after_cancel(warning_job); warning_job = None
    if timer_job: root.after_cancel(timer_job); timer_job = None
    if logo_job: root.after_cancel(logo_job); logo_job = None
    current_time = 0
    warning_label.config(text="")
    next_program_label.config(text="")
    hide_controls()

def reset_app(event=None):
    reset_all()
    show_input_screen()

def show_input_screen():
    root.attributes("-fullscreen", False)
    timer_frame.pack_forget()
    end_frame.pack_forget()
    input_frame.pack(expand=True, fill="both")

def show_timer_screen():
    root.attributes("-fullscreen", True)
    input_frame.pack_forget()
    end_frame.pack_forget()
    timer_frame.pack(expand=True, fill="both")

def show_end_screen():
    timer_frame.pack_forget()
    input_frame.pack_forget()
    end_frame.pack(expand=True, fill="both")

def check_custom(*args):
    if selected_person.get() == "Custom": custom_entry.pack(pady=5)
    else: custom_entry.pack_forget()

# -------- UI --------
root = tk.Tk()
root.title("MFM Ultimate Timer")
root.geometry("800x700")
root.configure(bg="black")
root.bind("<Escape>", reset_app)

# INPUT SCREEN
input_frame = tk.Frame(root, bg="black")
tk.Label(input_frame, text="ENTER TIME (MM:SS)", fg="cyan", bg="black", font=("Arial", 14, "bold")).pack(pady=(30,5))
entry = tk.Entry(input_frame, font=("Arial", 40, "bold"), justify="center", width=10)
entry.pack(pady=10)

selected_person = tk.StringVar(value="Good Morning Jesus")
tk.OptionMenu(input_frame, selected_person, 
              "Good Morning Jesus", "Opening Prayer", "Praise & Worship", "Hymn",
              "Search The Scripture","Testimony","Annoucement",
              "Special Number","Sermon","Tite & Offreing","Custom").pack(pady=10)

custom_entry = tk.Entry(input_frame, font=("Arial", 40), justify="center")
selected_person.trace("w", check_custom)

tk.Label(input_frame, text="NEXT PROGRAM", fg="white", bg="black").pack()
next_entry = tk.Entry(input_frame, font=("Arial", 30), justify="center", width=15)
next_entry.pack(pady=5)

tk.Button(input_frame, text="START TIMER", bg="white", fg="black", font=("Arial", 20, "bold"), command=start_timer).pack(pady=20)
tk.Button(input_frame, text="LIVE CLOCK", bg="white", fg="black", font=("Arial", 15, "bold"), command=start_live_time).pack()

# TIMER SCREEN
timer_frame = tk.Frame(root, bg="black")

# Main Content: Pushed towards top with small padding (20)
timer_label = tk.Label(timer_frame, font=("Arial", 250, "bold"), fg="white", bg="black")
timer_label.pack(pady=(20, 0))

name_label = tk.Label(timer_frame, font=("Arial", 80, "bold"), fg="cyan", bg="black")
name_label.pack(pady=(0, 2))

warning_label = tk.Label(timer_frame, font=("Arial", 60, "bold"), bg="black")
warning_label.pack(pady=2)

next_program_label = tk.Label(timer_frame, font=("Arial", 50, "bold"), fg="white", bg="black")
next_program_label.pack(pady=2)

# Buttons: Anchored to the bottom corners
exit_btn = tk.Button(timer_frame, text="RESET", font=("Arial", 10, "bold"), width=10, bg="white", fg="black", command=reset_app)
pause_btn = tk.Button(timer_frame, text="PAUSE", font=("Arial", 10, "bold"), width=10, bg="white", fg="black", command=toggle_pause)

# LOGO SETUP
try:
    original_logo = Image.open("mfm_logo.png").convert("RGBA").resize((130, 130))
    logo_photo = ImageTk.PhotoImage(original_logo)
    logo_label = tk.Label(timer_frame, image=logo_photo, bg="black")
except:
    original_logo = Image.new("RGBA", (130, 130), (0,0,0,0))
    logo_label = tk.Label(timer_frame, text="MFM", fg="white", bg="black")

# END SCREEN
end_frame = tk.Frame(root, bg="red")

show_input_screen()
root.mainloop()