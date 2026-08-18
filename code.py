from tkinter import*
from tkinter import messagebox
from tkinter import ttk

from sympy import root
def market():
    try:
        item = txtitem.get()
        price = float(txtprice.get())
        a = "C:\\Users\\INIOLUWA\\Desktop\\Coding.txt"
        with open("Coding.csv","a") as file:
            file.write(f"Item: {item}, Price: {price}\n")
        messagebox.showinfo("Success", "Data Saved Successfully")
    except ValueError:
        messagebox.showerror("Error", "Price must be a number")
ini=Tk()
ini.title("supamarket")
ini.geometry("400x300")
item=Label(ini,text="Item",font=("Arial",15))
item.grid(row=0,column=0,padx=10,pady=10)
txtitem=Entry(ini,font=("Arial",15))
txtitem.grid(row=0,column=1,padx=10,pady=10)
price=Label(ini,text="Price",font=("Arial",15))
price.grid(row=1,column=0,padx=10,pady=10)
txtprice=Entry(ini,font=("Arial",15))
txtprice.grid(row=1,column=1,padx=10,pady=10)
btn=Button(ini,text="Save to File",command=market,bg="blue",fg="white",relief=RAISED,font=("Arial",10))
btn.grid(row=2,column=0,columnspan=2,pady=10)
ini.mainloop()