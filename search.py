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
def Find():
    try:
        id = int(txtid.get())
        conn = connection_db()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM supamarket_table WHERE id=%s",
            (id,)
        )
        rows = cursor.fetchone()
        print(rows)
        if rows:
            txtitem.delete(0, END)
            txtprice.delete(0, END)
            txtitem.insert(0, rows[1])
            txtprice.insert(0, rows[2])
            messagebox.showinfo("Success", "Data Retrieved Successfully")
        else:
            messagebox.showwarning("Not Found", "No record found")
        cursor.close()
        conn.close()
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
btn = Button(root,text="Select",command=Find,bg="blue",fg="white",relief=RAISED,font=("Arial", 10))
btn.grid(row=3, column=0, columnspan=2, pady=10)
root.mainloop()