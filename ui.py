# from tkinter import *
# from tkinter import messagebox
# def add():
#     try:
#         number1 = int(txtnumber1.get())
#         number2 = int(txtnumber2.get())
#         add = number1 + number2
#         answer.delete(0, END)
#         answer.insert(0, add)
#     except ValueError:
#         messagebox.showerror("Error", "Please enter numeric values.")
# def subtract():
#     try:
#         number1 = int(txtnumber1.get())
#         number2 = int(txtnumber2.get())
#         sub = number1 - number2
#         answer.delete(0, END)
#         answer.insert(0, sub)
#     except ValueError:
#         messagebox.showerror("Error", "Please enter numeric values.")
# def multiply():
#     try:
#         number1 = int(txtnumber1.get())
#         number2 = int(txtnumber2.get())
#         mul = number1 * number2
#         answer.delete(0, END)
#         answer.insert(0, mul)
#     except ValueError:
#         messagebox.showerror("Error", "Please enter numeric values.")
# def divide():
#     try:
#         number1 = int(txtnumber1.get())
#         number2 = int(txtnumber2.get())
#         div = number1 / number2
#         answer.delete(0, END)
#         answer.insert(0, div)
#     except ValueError:
#         messagebox.showerror("Error", "Please enter numeric values.")
# root = Tk()
# root.title("Calculator")
# root.geometry("500x500")
# num1Label = Label(root, text="First Number")
# num1Label.grid(row=0, column=0, padx=10, pady=10)
# txtnumber1 = Entry(root)
# txtnumber1.grid(row=0, column=1)
# num2Label = Label(root, text="Second Number")
# num2Label.grid(row=1, column=0, padx=10, pady=10)
# txtnumber2 = Entry(root)
# txtnumber2.grid(row=1, column=1)
# answerLabel = Label(root, text="Answer")
# answerLabel.grid(row=2, column=0, padx=10, pady=10)
# answer = Entry(root)
# answer.grid(row=2, column=1, padx=10, pady=10)
# btn=Button(root, text="Add", command=add,bg="lightgray",fg="black").grid(row=3, column=0, padx=10, pady=10)
# btn=Button(root, text="Subtract", command=subtract,bg="lightgray",fg="black").grid(row=3, column=1, padx=10, pady=10)
# btn=Button(root, text="Multiply", command=multiply,bg="lightgray",fg="black").grid(row=4, column=0, padx=10, pady=10)
# btn=Button(root, text="Divide", command=divide,bg="lightgray",fg="black").grid(row=4, column=1, padx=10, pady=10)
# root.mainloop()







from tkinter import *
from tkinter import messagebox
import math
def cal (operation):
 try:
    a = float(txta.get())
    b = float(txtb.get()) 
    if operation=="+":
        result=a+b
    elif  operation=="-":
        result=a-b
    elif operation=="*":
        result=a*b
    elif operation=="/":
        result=a/b
        if b==0:
            messagebox.showerror("Error", "Cannot divide by zero")
            return
        result=a/b
    else:
        messagebox.showerror("Error", "Operation not allowed")
        return
    answer.delete(0,END)
    answer.insert(0, str(result))
 except ValueError:
   messagebox.showerror("Error", "Please enter numeric values.")
def suare_root():
    # c=float(txtc.get())
    squaroot=math.sqrt(float(txtc.get()))
    answer.delete(0, END)
    answer.insert(0, str(squaroot))
def clear():
     txta.delete(0, END)
     txtb.delete(0, END)
     answer.delete(0, END)
     txtc.delete(0, END)
     answer.delete(0, END)
root=Tk()
root.geometry("500x500")
a_label = Label(root, text="First Number")
a_label.grid(row=0,column=0,padx=10,pady=10)
txta = Entry(root)
txta.grid(row=0, column=1)
b_label = Label(root,text="Second number")
b_label.grid(row=1,column=0,padx=10,pady=10)
txtb=Entry(root)
txtb.grid(row=1,column=1)
c_label=Label(root,text="Number for Square Root")
c_label.grid(row=2,column=0,padx=10,pady=10)
txtc=Entry(root)
txtc.grid(row=2,column=1)
answerLabel = Label(root, text="Answer")
answerLabel.grid(row=3, column=1, padx=10, pady=10)
answer = Entry(root)
answer.grid(row=3, column=1, padx=10, pady=10)
btn=Button (root,text="+",command=lambda:cal("+")).grid(row=5, column=0, padx=10, pady=10)
btn=Button (root,text="-",command=lambda:cal("-")).grid(row=5, column=1, padx=10, pady=10)
btn=Button (root,text="*",command=lambda:cal("*")).grid(row=6, column=0, padx=10, pady=10)
btn=Button (root,text="/",command=lambda:cal("/")).grid(row=6, column=1, padx=10, pady=10)
btn=Button(root,text="Square Root",command=suare_root).grid(row=7,column=0,padx=10,pady=10)
btn=Button(root,text="AC",command=clear).grid(row=7,column=1,padx=10,pady=10)
root.mainloop()