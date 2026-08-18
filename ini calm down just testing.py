from tkinter import *
from tkinter import messagebox
import mysql.connector
def connection_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="supamarket_db"
    )
def insert():
    try:
        id = int(txtid.get())
        item = txtitem.get()
        price = float(txtprice.get())
        conn = connection_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO supamarket_table(id, item, price) VALUES(%s, %s, %s)",
            (id, item, price)
        )
        conn.commit()
        cursor.close()
        conn.close()
        messagebox.showinfo("Success", "Record Inserted Successfully")
    except Exception as e:
        messagebox.showerror("Error", "Not saved")
def Find():
    try:
        id = int(txtid.get())
        conn = connection_db()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM supamarket_table WHERE id=%s",
            (id,)
        )
        row = cursor.fetchone()
        if row:
            txtitem.delete(0, END)
            txtprice.delete(0, END)
            txtitem.insert(0, row[1])
            txtprice.insert(0, row[2])
            messagebox.showinfo("Success", "Record Found")
        else:
            messagebox.showwarning("Not Found", "Record Not Found")
        cursor.close()
        conn.close()
    except Exception as e:
        messagebox.showerror("Error", "Error")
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
        if cursor.rowcount > 0:
            messagebox.showinfo("Success", "Record Updated Successfully")
        else:
            messagebox.showwarning("Not Found", "Record Not Found")
        cursor.close()
        conn.close()
    except Exception as e:
        messagebox.showerror("Error", str(e)) 
def delete():
    try:
        id = int(txtid.get())
        conn = connection_db()
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM supamarket_table WHERE id=%s",
            (id,)
        )
        conn.commit()
        if cursor.rowcount > 0:
            messagebox.showinfo("Success", "Record Deleted Successfully")
            txtid.delete(0, END)
            txtitem.delete(0, END)
            txtprice.delete(0, END)
        else:
            messagebox.showwarning("Not Found", "Record Not Found")
        cursor.close()
        conn.close()
    except Exception as e:
        messagebox.showerror("Error", str(e))
root = Tk()
root.title("Supamarket CRUD")
root.geometry("650x300")
Label(root, text="ID", font=("Arial", 15)).grid(row=0, column=0, padx=10, pady=10)
txtid = Entry(root)
txtid.grid(row=0, column=1, padx=10, pady=10)
Label(root, text="Item", font=("Arial", 15)).grid(row=1, column=0, padx=10, pady=10)
txtitem = Entry(root)
txtitem.grid(row=1, column=1, padx=10, pady=10)
Label(root, text="Price", font=("Arial", 15)).grid(row=2, column=0, padx=10, pady=10)
txtprice = Entry(root)
txtprice.grid(row=2, column=1, padx=10, pady=10)
Button(root, text="Insert", width=10, bg="green", fg="white",
       command=insert).grid(row=3, column=0, padx=5, pady=20)
Button(root, text="Find", width=10, bg="blue", fg="white",
       command=Find).grid(row=3, column=1, padx=5, pady=20)
Button(root, text="Update", width=10, bg="orange", fg="white",
       command=update).grid(row=3, column=2, padx=5, pady=20)
Button(root, text="Delete", width=10, bg="red", fg="white",
       command=delete).grid(row=3, column=3, padx=5, pady=20)
root.mainloop()