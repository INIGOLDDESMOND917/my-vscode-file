from tkinter import *

root = Tk()
root.title("Professional Calculator")
root.geometry("420x600")
root.resizable(False, False)
root.configure(bg="#202124")

expression = StringVar()

display = Entry(
    root,
    textvariable=expression,
    font=("Arial", 28),
    bd=0,
    bg="#202124",
    fg="white",
    justify="right",
    insertbackground="white"
)
display.pack(fill="both", padx=15, pady=20, ipady=20)


def press(value):
    expression.set(expression.get() + str(value))


def clear():
    expression.set("")


def backspace():
    expression.set(expression.get()[:-1])


def calculate():
    try:
        result = str(eval(expression.get()))
        expression.set(result)
    except:
        expression.set("Error")


buttons = [
    ['C', '(', ')', '⌫'],
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '%', '+'],
]

frame = Frame(root, bg="#202124")
frame.pack(expand=True, fill="both", padx=10, pady=10)

for r in range(5):
    for c in range(4):
        text = buttons[r][c]

        if text == "C":
            cmd = clear
            color = "#d9534f"

        elif text == "⌫":
            cmd = backspace
            color = "#f0ad4e"

        else:
            cmd = lambda t=text: press(t)
            color = "#3c4043"

        Button(
            frame,
            text=text,
            font=("Arial", 18, "bold"),
            bg=color,
            fg="white",
            bd=0,
            command=cmd,
            activebackground="#5f6368",
            activeforeground="white"
        ).grid(row=r, column=c, sticky="nsew", padx=5, pady=5)

equal_btn = Button(
    frame,
    text="=",
    font=("Arial", 20, "bold"),
    bg="#4285F4",
    fg="white",
    bd=0,
    command=calculate,
    activebackground="#5f6368"
)

equal_btn.grid(row=5, column=0, columnspan=4,
               sticky="nsew", padx=5, pady=5)

for i in range(6):
    frame.rowconfigure(i, weight=1)

for j in range(4):
    frame.columnconfigure(j, weight=1)


def key(event):
    k = event.keysym

    if k in ('Return', 'KP_Enter'):
        calculate()

    elif k == 'BackSpace':
        backspace()

    elif k == 'Escape':
        clear()

    elif event.char in "0123456789+-*/().%":
        press(event.char)


root.bind("<Key>", key)

display.focus()

root.mainloop()