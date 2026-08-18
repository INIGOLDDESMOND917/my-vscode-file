import tkinter as tk
from tkinter import messagebox
def timer():
    try:
       min=int(txtmin.get())
       output.delete("1.0",tk.END)
       while min >=0:
        output.insert(tk.END,str(min))
        min-=1
    except ValueError:
      messagebox.showerror("error","enter a valid number")
root=tk.Tk()
root.title=("timer")
tk.Label(root,text=("min")).grid(row=0,column=0,padx=5,pady=10)
txtmin=tk.Entry(root).grid(row=0, column=1, padx=10, pady=5)
tk.Button(root, text="Start", command=timer).grid(row=1, column=0, columnspan=2, pady=10)
output = tk.Text(root, height=10, width=20)
output.grid(row=2, column=0, columnspan=2, padx=10, pady=10)
root.mainloop()
