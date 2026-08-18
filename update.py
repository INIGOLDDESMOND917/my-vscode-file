from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import mysql.connector
def connection_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="supamarket_db"
    )
def update():
    try:
        id = int(txtid.get())
        item = txtitem.get()
        price = float(txtprice.get())
        conn = connection_db()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE supamarket_table SET item=%s, price=%s WHERE id=%s",
            (item, price, id)
        )
        conn.commit()
        cursor.close()
        conn.close()
        messagebox.showinfo("Success", "Data Updated Successfully")
    except Exception as e:
        messagebox.showerror("Error", str(e))
root = Tk()
root.title("supamarket")
root.geometry("400x300")
id = Label(root, text="ID", font=("Arial", 15))
id.grid(row=0, column=0, padx=10, pady=10)
txtid = Entry(root)
txtid.grid(row=0, column=1, padx=10, pady=10)
item = Label(root, text="Item", font=("Arial", 15))
item.grid(row=1, column=0, padx=10, pady=10)
txtitem = Entry(root)
txtitem.grid(row=1, column=1, padx=10, pady=10)
price = Label(root, text="Price", font=("Arial", 15))
price.grid(row=2, column=0, padx=10, pady=10)
txtprice = Entry(root)
txtprice.grid(row=2, column=1, padx=10, pady=10)
btn = Button(root,text="Update",command=update,bg="blue",fg="white",relief=RAISED,font=("Arial", 10))
btn.grid(row=3, column=0, columnspan=2, pady=10)
root.mainloop()