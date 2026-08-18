#!/usr/bin/env python3
"""
Pharmacy Management System
Complete application with inventory, POS, prescriptions, reports
All in one file - Professional Grade
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from tkinter.simpledialog import askstring
import json
import os
from datetime import datetime, timedelta
from collections import defaultdict
import uuid

# ==================== DATA MANAGER ====================
class DataManager:
    def __init__(self):
        self.data_file = "pharmacy_data.json"
        self.data = self.load_data()

    def load_data(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except:
                pass
        return {
            "medicines": {},
            "sales": [],
            "prescriptions": [],
            "suppliers": {},
            "customers": {},
            "users": {"admin": "admin123"},
            "settings": {"low_stock_threshold": 10}
        }

    def save_data(self):
        with open(self.data_file, 'w') as f:
            json.dump(self.data, f, indent=2, default=str)

    def get_medicines(self):
        return self.data["medicines"]

    def add_medicine(self, med_id, name, category, quantity, price, supplier, expiry, description=""):
        self.data["medicines"][med_id] = {
            "id": med_id,
            "name": name,
            "category": category,
            "quantity": int(quantity),
            "price": float(price),
            "supplier": supplier,
            "expiry": expiry,
            "description": description,
            "added_date": datetime.now().strftime("%Y-%m-%d"),
            "status": "In Stock" if int(quantity) > 0 else "Out of Stock"
        }
        self.save_data()

    def update_medicine(self, med_id, **kwargs):
        if med_id in self.data["medicines"]:
            for key, value in kwargs.items():
                self.data["medicines"][med_id][key] = value
            qty = self.data["medicines"][med_id]["quantity"]
            self.data["medicines"][med_id]["status"] = "In Stock" if qty > 0 else "Out of Stock"
            self.save_data()
            return True
        return False

    def delete_medicine(self, med_id):
        if med_id in self.data["medicines"]:
            del self.data["medicines"][med_id]
            self.save_data()
            return True
        return False

    def add_sale(self, items, total, customer, payment_method, user):
        sale = {
            "id": str(uuid.uuid4())[:8].upper(),
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "items": items,
            "total": total,
            "customer": customer,
            "payment_method": payment_method,
            "user": user
        }
        self.data["sales"].append(sale)
        self.save_data()
        return sale["id"]

    def add_prescription(self, customer, doctor, medicines, notes):
        prescription = {
            "id": str(uuid.uuid4())[:8].upper(),
            "date": datetime.now().strftime("%Y-%m-%d"),
            "customer": customer,
            "doctor": doctor,
            "medicines": medicines,
            "notes": notes,
            "status": "Pending"
        }
        self.data["prescriptions"].append(prescription)
        self.save_data()
        return prescription["id"]

    def get_low_stock(self):
        threshold = self.data["settings"]["low_stock_threshold"]
        return [m for m in self.data["medicines"].values() if m["quantity"] <= threshold and m["quantity"] > 0]

    def get_out_of_stock(self):
        return [m for m in self.data["medicines"].values() if m["quantity"] == 0]

    def get_expiring_soon(self, days=30):
        soon = datetime.now() + timedelta(days=days)
        expiring = []
        for med in self.data["medicines"].values():
            try:
                exp = datetime.strptime(med["expiry"], "%Y-%m-%d")
                if exp <= soon:
                    expiring.append(med)
            except:
                pass
        return expiring

# ==================== LOGIN WINDOW ====================
class LoginWindow:
    def __init__(self, root, on_login):
        self.root = root
        self.on_login = on_login
        self.root.title("PharmacyPro - Login")
        self.root.geometry("400x500")
        self.root.configure(bg="#1a5276")
        self.root.resizable(False, False)

        self.setup_ui()

    def setup_ui(self):
        # Logo/Title
        tk.Label(self.root, text="💊", font=("Segoe UI", 64), bg="#1a5276").pack(pady=20)
        tk.Label(self.root, text="PharmacyPro", font=("Segoe UI", 24, "bold"), 
                bg="#1a5276", fg="white").pack()
        tk.Label(self.root, text="Management System", font=("Segoe UI", 12), 
                bg="#1a5276", fg="#aed6f1").pack(pady=5)

        # Login Frame
        frame = tk.Frame(self.root, bg="white", padx=30, pady=30)
        frame.pack(pady=30, fill="x", padx=40)

        tk.Label(frame, text="Username", font=("Segoe UI", 11), bg="white").pack(anchor="w")
        self.username = tk.Entry(frame, font=("Segoe UI", 12), width=25, bd=1, relief="solid")
        self.username.pack(pady=(5, 15), fill="x")

        tk.Label(frame, text="Password", font=("Segoe UI", 11), bg="white").pack(anchor="w")
        self.password = tk.Entry(frame, font=("Segoe UI", 12), width=25, show="●", bd=1, relief="solid")
        self.password.pack(pady=(5, 5), fill="x")

        # Login Button - Explicit height and styling
        login_btn = tk.Button(frame, text="LOGIN", font=("Segoe UI", 12, "bold"), 
                             bg="#2980b9", fg="black", width=20, height=2,
                             cursor="hand2", command=self.login,
                             activebackground="#1a5276", activeforeground="white",
                             bd=0, relief="flat")
        login_btn.pack(pady=10)

        self.status = tk.Label(frame, text="", font=("Segoe UI", 10), bg="white", fg="red")
        self.status.pack()

        # Bind Enter key
        self.password.bind("<Return>", lambda e: self.login())

    def login(self):
        user = self.username.get().strip()
        pwd = self.password.get().strip()

        dm = DataManager()
        if user in dm.data["users"] and dm.data["users"][user] == pwd:
            self.root.destroy()
            self.on_login(user)
        else:
            self.status.config(text="Invalid username or password!")
# ==================== MAIN APPLICATION ====================
class PharmacyApp:
    def __init__(self, root, username):
        self.root = root
        self.username = username
        self.dm = DataManager()
        self.cart = []

        self.root.title(f"PharmacyPro - {username}")
        self.root.geometry("1400x900")
        self.root.configure(bg="#f0f4f8")
        self.root.state("zoomed")

        self.setup_styles()
        self.setup_ui()
        self.load_sample_data()
        self.show_dashboard()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=30)
        style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"), background="#2980b9", foreground="white")
        style.configure("TButton", font=("Segoe UI", 10), padding=8)
        style.configure("TNotebook.Tab", font=("Segoe UI", 11, "bold"), padding=(20, 8))

    def setup_ui(self):
        # Top Bar
        top_bar = tk.Frame(self.root, bg="#1a5276", height=60)
        top_bar.pack(fill="x")
        top_bar.pack_propagate(False)

        tk.Label(top_bar, text="💊 PharmacyPro", font=("Segoe UI", 18, "bold"), 
                bg="#1a5276", fg="white").pack(side="left", padx=20)

        # Quick Stats
        self.stat_frame = tk.Frame(top_bar, bg="#1a5276")
        self.stat_frame.pack(side="right", padx=20)

        self.stat_labels = {}
        stats = [("Total Items", "#2ecc71"), ("Low Stock", "#f39c12"), ("Out of Stock", "#e74c3c")]
        for text, color in stats:
            f = tk.Frame(self.stat_frame, bg=color, padx=15, pady=5)
            f.pack(side="left", padx=5)
            tk.Label(f, text=text, font=("Segoe UI", 9), bg=color, fg="white").pack()
            lbl = tk.Label(f, text="0", font=("Segoe UI", 14, "bold"), bg=color, fg="white")
            lbl.pack()
            self.stat_labels[text] = lbl

        # Sidebar
        sidebar = tk.Frame(self.root, bg="#2c3e50", width=200)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        menu_items = [
            ("📊 Dashboard", self.show_dashboard),
            ("💊 Inventory", self.show_inventory),
            ("🛒 Point of Sale", self.show_pos),
            ("📋 Prescriptions", self.show_prescriptions),
            ("📈 Reports", self.show_reports),
            ("⚙️ Settings", self.show_settings)
        ]

        tk.Label(sidebar, text=f"Welcome,\n{self.username}", font=("Segoe UI", 12, "bold"), 
                bg="#2c3e50", fg="white", wraplength=180).pack(pady=20)

        for text, cmd in menu_items:
            btn = tk.Button(sidebar, text=text, font=("Segoe UI", 11), bg="#34495e", 
                          fg="white", bd=0, padx=20, pady=12, anchor="w", cursor="hand2",
                          activebackground="#2980b9", command=cmd)
            btn.pack(fill="x", pady=2)

        tk.Button(sidebar, text="🚪 Logout", font=("Segoe UI", 11), bg="#c0392b", 
                 fg="white", bd=0, padx=20, pady=12, anchor="w", cursor="hand2",
                 activebackground="#922b21", command=self.logout).pack(fill="x", pady=20, side="bottom")

        # Main Content Area
        self.main_frame = tk.Frame(self.root, bg="#f0f4f8")
        self.main_frame.pack(side="left", fill="both", expand=True, padx=20, pady=20)

        self.update_stats()

    def clear_main(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def update_stats(self):
        meds = self.dm.get_medicines()
        self.stat_labels["Total Items"].config(text=str(len(meds)))
        self.stat_labels["Low Stock"].config(text=str(len(self.dm.get_low_stock())))
        self.stat_labels["Out of Stock"].config(text=str(len(self.dm.get_out_of_stock())))

    # ==================== DASHBOARD ====================
    def show_dashboard(self):
        self.clear_main()

        tk.Label(self.main_frame, text="Dashboard", font=("Segoe UI", 24, "bold"), 
                bg="#f0f4f8", fg="#2c3e50").pack(anchor="w", pady=(0, 20))

        # Cards Frame
        cards = tk.Frame(self.main_frame, bg="#f0f4f8")
        cards.pack(fill="x")

        # Alert Cards
        alerts = [
            ("Low Stock Items", self.dm.get_low_stock(), "#f39c12", "⚠️"),
            ("Out of Stock", self.dm.get_out_of_stock(), "#e74c3c", "❌"),
            ("Expiring Soon", self.dm.get_expiring_soon(), "#9b59b6", "⏰")
        ]

        for title, items, color, icon in alerts:
            card = tk.Frame(cards, bg="white", padx=20, pady=20, bd=1, relief="solid")
            card.pack(side="left", fill="both", expand=True, padx=10)

            tk.Label(card, text=f"{icon} {title}", font=("Segoe UI", 14, "bold"), 
                    bg="white", fg=color).pack(anchor="w")
            tk.Label(card, text=str(len(items)), font=("Segoe UI", 32, "bold"), 
                    bg="white", fg=color).pack(pady=10)

            for item in items[:3]:
                tk.Label(card, text=f"• {item['name']} ({item['quantity']} left)", 
                        font=("Segoe UI", 10), bg="white", fg="#555").pack(anchor="w")
            if len(items) > 3:
                tk.Label(card, text=f"+{len(items)-3} more...", font=("Segoe UI", 9, "italic"), 
                        bg="white", fg="#999").pack(anchor="w")

        # Recent Sales
        tk.Label(self.main_frame, text="Recent Sales", font=("Segoe UI", 16, "bold"), 
                bg="#f0f4f8", fg="#2c3e50").pack(anchor="w", pady=(30, 10))

        tree = ttk.Treeview(self.main_frame, columns=("ID", "Date", "Customer", "Items", "Total"), 
                           show="headings", height=8)
        tree.pack(fill="both", expand=True)

        for col in ["ID", "Date", "Customer", "Items", "Total"]:
            tree.heading(col, text=col)
            tree.column(col, width=150)

        for sale in reversed(self.dm.data["sales"][-10:]):
            tree.insert("", "end", values=(
                sale["id"], sale["date"], sale["customer"], 
                len(sale["items"]), f"${sale['total']:.2f}"
            ))

    # ==================== INVENTORY ====================
    def show_inventory(self):
        self.clear_main()

        # Header
        header = tk.Frame(self.main_frame, bg="#f0f4f8")
        header.pack(fill="x", pady=(0, 20))

        tk.Label(header, text="Inventory Management", font=("Segoe UI", 24, "bold"), 
                bg="#f0f4f8", fg="#2c3e50").pack(side="left")

        btn_frame = tk.Frame(header, bg="#f0f4f8")
        btn_frame.pack(side="right")

        tk.Button(btn_frame, text="➕ Add Medicine", font=("Segoe UI", 11), bg="#27ae60", 
                 fg="white", padx=20, cursor="hand2", command=self.add_medicine_dialog).pack(side="left", padx=5)
        tk.Button(btn_frame, text="🔄 Refresh", font=("Segoe UI", 11), bg="#3498db", 
                 fg="white", padx=20, cursor="hand2", command=self.show_inventory).pack(side="left", padx=5)

        # Search
        search_frame = tk.Frame(self.main_frame, bg="#f0f4f8")
        search_frame.pack(fill="x", pady=(0, 10))

        tk.Label(search_frame, text="Search:", font=("Segoe UI", 11), bg="#f0f4f8").pack(side="left")
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, font=("Segoe UI", 11), width=40, textvariable=self.search_var)
        search_entry.pack(side="left", padx=10)
        search_entry.bind("<KeyRelease>", lambda e: self.filter_inventory())

        # Filter buttons
        tk.Button(search_frame, text="All", font=("Segoe UI", 10), bg="#ecf0f1", 
                 cursor="hand2", command=lambda: self.filter_inventory("all")).pack(side="left", padx=2)
        tk.Button(search_frame, text="In Stock", font=("Segoe UI", 10), bg="#d5f4e6", 
                 cursor="hand2", command=lambda: self.filter_inventory("in")).pack(side="left", padx=2)
        tk.Button(search_frame, text="Low Stock", font=("Segoe UI", 10), bg="#fdebd0", 
                 cursor="hand2", command=lambda: self.filter_inventory("low")).pack(side="left", padx=2)
        tk.Button(search_frame, text="Out of Stock", font=("Segoe UI", 10), bg="#fadbd8", 
                 cursor="hand2", command=lambda: self.filter_inventory("out")).pack(side="left", padx=2)

        # Tree
        columns = ("ID", "Name", "Category", "Quantity", "Price", "Supplier", "Expiry", "Status")
        self.inv_tree = ttk.Treeview(self.main_frame, columns=columns, show="headings", height=20)
        self.inv_tree.pack(fill="both", expand=True)

        col_widths = {"ID": 80, "Name": 200, "Category": 120, "Quantity": 80, 
                     "Price": 80, "Supplier": 150, "Expiry": 100, "Status": 100}
        for col in columns:
            self.inv_tree.heading(col, text=col)
            self.inv_tree.column(col, width=col_widths.get(col, 100))

        # Scrollbar
        scrollbar = ttk.Scrollbar(self.inv_tree, orient="vertical", command=self.inv_tree.yview)
        self.inv_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        # Context menu
        self.inv_tree.bind("<Double-1>", self.edit_medicine)
        self.inv_tree.bind("<Button-3>", self.show_context_menu)

        self.load_inventory()

    def load_inventory(self, filter_type="all", search=""):
        for item in self.inv_tree.get_children():
            self.inv_tree.delete(item)

        for med in self.dm.get_medicines().values():
            if search and search.lower() not in med["name"].lower() and search.lower() not in med["id"].lower():
                continue

            if filter_type == "in" and med["quantity"] <= 0:
                continue
            if filter_type == "low" and (med["quantity"] > self.dm.data["settings"]["low_stock_threshold"] or med["quantity"] == 0):
                continue
            if filter_type == "out" and med["quantity"] != 0:
                continue

            tag = ""
            if med["quantity"] == 0:
                tag = "out"
            elif med["quantity"] <= self.dm.data["settings"]["low_stock_threshold"]:
                tag = "low"

            self.inv_tree.insert("", "end", values=(
                med["id"], med["name"], med["category"], med["quantity"], 
                f"${med['price']:.2f}", med["supplier"], med["expiry"], med["status"]
            ), tags=(tag,))

        self.inv_tree.tag_configure("out", background="#fadbd8")
        self.inv_tree.tag_configure("low", background="#fdebd0")

    def filter_inventory(self, filter_type=None):
        if filter_type:
            self.current_filter = filter_type
        else:
            self.current_filter = getattr(self, "current_filter", "all")
        self.load_inventory(self.current_filter, self.search_var.get())

    def show_context_menu(self, event):
        item = self.inv_tree.identify_row(event.y)
        if item:
            self.inv_tree.selection_set(item)
            menu = tk.Menu(self.root, tearoff=0)
            menu.add_command(label="Edit", command=lambda: self.edit_medicine(None))
            menu.add_command(label="Delete", command=self.delete_medicine)
            menu.add_command(label="Add Stock", command=self.add_stock_dialog)
            menu.post(event.x_root, event.y_root)

    def add_medicine_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Add Medicine")
        dialog.geometry("500x600")
        dialog.transient(self.root)
        dialog.grab_set()

        fields = [
            ("Medicine ID", "MED" + str(len(self.dm.get_medicines()) + 1).zfill(4)),
            ("Name", ""), ("Category", ""), ("Quantity", ""), 
            ("Price", ""), ("Supplier", ""), ("Expiry (YYYY-MM-DD)", ""),
            ("Description", "")
        ]

        entries = {}
        for label, default in fields:
            tk.Label(dialog, text=label + ":", font=("Segoe UI", 11)).pack(anchor="w", padx=20, pady=(10, 0))
            entry = tk.Entry(dialog, font=("Segoe UI", 11), width=40)
            entry.insert(0, default)
            entry.pack(padx=20, pady=5, fill="x")
            entries[label.split(" (")[0].lower().replace(" ", "_")] = entry

        def save():
            try:
                self.dm.add_medicine(
                    entries["medicine_id"].get(),
                    entries["name"].get(),
                    entries["category"].get(),
                    int(entries["quantity"].get()),
                    float(entries["price"].get()),
                    entries["supplier"].get(),
                    entries["expiry"].get(),
                    entries["description"].get()
                )
                messagebox.showinfo("Success", "Medicine added successfully!")
                dialog.destroy()
                self.load_inventory()
                self.update_stats()
            except Exception as e:
                messagebox.showerror("Error", str(e))

        tk.Button(dialog, text="Save", font=("Segoe UI", 12, "bold"), bg="#27ae60", 
                 fg="white", padx=30, command=save).pack(pady=20)

    def edit_medicine(self, event):
        selected = self.inv_tree.selection()
        if not selected:
            return

        med_id = self.inv_tree.item(selected[0])["values"][0]
        med = self.dm.get_medicines().get(med_id)
        if not med:
            return

        dialog = tk.Toplevel(self.root)
        dialog.title(f"Edit Medicine - {med['name']}")
        dialog.geometry("500x500")
        dialog.transient(self.root)
        dialog.grab_set()

        fields = [
            ("Name", med["name"]), ("Category", med["category"]), 
            ("Quantity", str(med["quantity"])), ("Price", str(med["price"])),
            ("Supplier", med["supplier"]), ("Expiry", med["expiry"])
        ]

        entries = {}
        for label, value in fields:
            tk.Label(dialog, text=label + ":", font=("Segoe UI", 11)).pack(anchor="w", padx=20, pady=(10, 0))
            entry = tk.Entry(dialog, font=("Segoe UI", 11), width=40)
            entry.insert(0, value)
            entry.pack(padx=20, pady=5, fill="x")
            entries[label.lower()] = entry

        def save():
            try:
                self.dm.update_medicine(
                    med_id,
                    name=entries["name"].get(),
                    category=entries["category"].get(),
                    quantity=int(entries["quantity"].get()),
                    price=float(entries["price"].get()),
                    supplier=entries["supplier"].get(),
                    expiry=entries["expiry"].get()
                )
                messagebox.showinfo("Success", "Medicine updated!")
                dialog.destroy()
                self.load_inventory()
                self.update_stats()
            except Exception as e:
                messagebox.showerror("Error", str(e))

        tk.Button(dialog, text="Update", font=("Segoe UI", 12, "bold"), bg="#2980b9", 
                 fg="white", padx=30, command=save).pack(pady=20)

    def delete_medicine(self):
        selected = self.inv_tree.selection()
        if not selected:
            return

        med_id = self.inv_tree.item(selected[0])["values"][0]
        if messagebox.askyesno("Confirm", f"Delete medicine {med_id}?"):
            self.dm.delete_medicine(med_id)
            self.load_inventory()
            self.update_stats()

    def add_stock_dialog(self):
        selected = self.inv_tree.selection()
        if not selected:
            return

        med_id = self.inv_tree.item(selected[0])["values"][0]
        amount = askstring("Add Stock", "Enter quantity to add:")
        if amount and amount.isdigit():
            med = self.dm.get_medicines()[med_id]
            self.dm.update_medicine(med_id, quantity=med["quantity"] + int(amount))
            self.load_inventory()
            self.update_stats()

    # ==================== POINT OF SALE ====================
    def show_pos(self):
        self.clear_main()
        self.cart = []

        tk.Label(self.main_frame, text="Point of Sale", font=("Segoe UI", 24, "bold"), 
                bg="#f0f4f8", fg="#2c3e50").pack(anchor="w", pady=(0, 20))

        # Split frame
        paned = tk.PanedWindow(self.main_frame, orient="horizontal")
        paned.pack(fill="both", expand=True)

        # Left - Product Selection
        left = tk.Frame(paned, bg="#f0f4f8")
        paned.add(left, width=700)

        # Search
        search_frame = tk.Frame(left, bg="#f0f4f8")
        search_frame.pack(fill="x", pady=(0, 10))

        tk.Label(search_frame, text="Search Medicine:", font=("Segoe UI", 11), bg="#f0f4f8").pack(side="left")
        self.pos_search = tk.Entry(search_frame, font=("Segoe UI", 11), width=30)
        self.pos_search.pack(side="left", padx=10)
        self.pos_search.bind("<KeyRelease>", lambda e: self.load_pos_products())

        # Products Tree
        self.pos_tree = ttk.Treeview(left, columns=("ID", "Name", "Price", "Stock"), show="headings", height=15)
        self.pos_tree.pack(fill="both", expand=True)

        for col in ["ID", "Name", "Price", "Stock"]:
            self.pos_tree.heading(col, text=col)
            self.pos_tree.column(col, width=150)

        self.pos_tree.bind("<Double-1>", self.add_to_cart)

        # Right - Cart
        right = tk.Frame(paned, bg="white", padx=20, pady=20)
        paned.add(right, width=500)

        tk.Label(right, text="🛒 Current Cart", font=("Segoe UI", 18, "bold"), bg="white").pack(anchor="w")

        self.cart_tree = ttk.Treeview(right, columns=("Item", "Qty", "Price", "Total"), show="headings", height=10)
        self.cart_tree.pack(fill="x", pady=20)

        for col in ["Item", "Qty", "Price", "Total"]:
            self.cart_tree.heading(col, text=col)
            self.cart_tree.column(col, width=100)

        # Customer Info
        tk.Label(right, text="Customer Name:", font=("Segoe UI", 11), bg="white").pack(anchor="w")
        self.customer_name = tk.Entry(right, font=("Segoe UI", 11), width=30)
        self.customer_name.pack(anchor="w", pady=(5, 10))

        tk.Label(right, text="Payment Method:", font=("Segoe UI", 11), bg="white").pack(anchor="w")
        self.payment_method = ttk.Combobox(right, values=["Cash", "Card", "Insurance", "Mobile Money"], 
                                          font=("Segoe UI", 11), width=28)
        self.payment_method.set("Cash")
        self.payment_method.pack(anchor="w", pady=(5, 10))

        # Total
        self.total_label = tk.Label(right, text="Total: $0.00", font=("Segoe UI", 20, "bold"), 
                                   bg="white", fg="#27ae60")
        self.total_label.pack(pady=20)

        btn_frame = tk.Frame(right, bg="white")
        btn_frame.pack(fill="x")

        tk.Button(btn_frame, text="❌ Clear", font=("Segoe UI", 11), bg="#e74c3c", 
                 fg="white", padx=20, cursor="hand2", command=self.clear_cart).pack(side="left", padx=5)
        tk.Button(btn_frame, text="💰 Checkout", font=("Segoe UI", 12, "bold"), bg="#27ae60", 
                 fg="white", padx=30, cursor="hand2", command=self.checkout).pack(side="right", padx=5)

        self.load_pos_products()

    def load_pos_products(self):
        for item in self.pos_tree.get_children():
            self.pos_tree.delete(item)

        search = self.pos_search.get().lower() if hasattr(self, "pos_search") else ""

        for med in self.dm.get_medicines().values():
            if med["quantity"] > 0:
                if search and search not in med["name"].lower() and search not in med["id"].lower():
                    continue
                self.pos_tree.insert("", "end", values=(
                    med["id"], med["name"], f"${med['price']:.2f}", med["quantity"]
                ))

    def add_to_cart(self, event):
        selected = self.pos_tree.selection()
        if not selected:
            return

        values = self.pos_tree.item(selected[0])["values"]
        med_id = values[0]
        med = self.dm.get_medicines()[med_id]

        # Check if already in cart
        for i, item in enumerate(self.cart):
            if item["id"] == med_id:
                if item["qty"] < med["quantity"]:
                    self.cart[i]["qty"] += 1
                self.update_cart_display()
                return

        self.cart.append({
            "id": med_id,
            "name": med["name"],
            "price": med["price"],
            "qty": 1,
            "max": med["quantity"]
        })
        self.update_cart_display()

    def update_cart_display(self):
        for item in self.cart_tree.get_children():
            self.cart_tree.delete(item)

        total = 0
        for item in self.cart:
            item_total = item["price"] * item["qty"]
            total += item_total
            self.cart_tree.insert("", "end", values=(
                item["name"], item["qty"], f"${item['price']:.2f}", f"${item_total:.2f}"
            ))

        self.total_label.config(text=f"Total: ${total:.2f}")

    def clear_cart(self):
        self.cart = []
        self.update_cart_display()

    def checkout(self):
        if not self.cart:
            messagebox.showwarning("Warning", "Cart is empty!")
            return

        customer = self.customer_name.get().strip() or "Walk-in Customer"
        payment = self.payment_method.get()
        total = sum(item["price"] * item["qty"] for item in self.cart)

        # Update stock
        for item in self.cart:
            med = self.dm.get_medicines()[item["id"]]
            self.dm.update_medicine(item["id"], quantity=med["quantity"] - item["qty"])

        # Save sale
        sale_id = self.dm.add_sale(self.cart, total, customer, payment, self.username)

        messagebox.showinfo("Success", f"Sale completed!\nReceipt ID: {sale_id}\nTotal: ${total:.2f}")
        self.clear_cart()
        self.load_pos_products()
        self.update_stats()

    # ==================== PRESCRIPTIONS ====================
    def show_prescriptions(self):
        self.clear_main()

        header = tk.Frame(self.main_frame, bg="#f0f4f8")
        header.pack(fill="x", pady=(0, 20))

        tk.Label(header, text="Prescriptions", font=("Segoe UI", 24, "bold"), 
                bg="#f0f4f8", fg="#2c3e50").pack(side="left")

        tk.Button(header, text="➕ New Prescription", font=("Segoe UI", 11), bg="#9b59b6", 
                 fg="white", padx=20, cursor="hand2", command=self.new_prescription).pack(side="right")

        # Tree
        tree = ttk.Treeview(self.main_frame, columns=("ID", "Date", "Customer", "Doctor", "Status"), 
                           show="headings", height=20)
        tree.pack(fill="both", expand=True)

        for col in ["ID", "Date", "Customer", "Doctor", "Status"]:
            tree.heading(col, text=col)
            tree.column(col, width=150)

        for presc in reversed(self.dm.data["prescriptions"]):
            tree.insert("", "end", values=(
                presc["id"], presc["date"], presc["customer"], presc["doctor"], presc["status"]
            ))

    def new_prescription(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("New Prescription")
        dialog.geometry("600x700")
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(dialog, text="Customer Name:", font=("Segoe UI", 11)).pack(anchor="w", padx=20, pady=(10, 0))
        customer = tk.Entry(dialog, font=("Segoe UI", 11), width=50)
        customer.pack(padx=20, pady=5, fill="x")

        tk.Label(dialog, text="Doctor Name:", font=("Segoe UI", 11)).pack(anchor="w", padx=20, pady=(10, 0))
        doctor = tk.Entry(dialog, font=("Segoe UI", 11), width=50)
        doctor.pack(padx=20, pady=5, fill="x")

        tk.Label(dialog, text="Medicines (one per line - Name|Dosage|Duration):", 
                font=("Segoe UI", 11)).pack(anchor="w", padx=20, pady=(10, 0))
        medicines = scrolledtext.ScrolledText(dialog, font=("Segoe UI", 11), width=50, height=10)
        medicines.pack(padx=20, pady=5, fill="both", expand=True)

        tk.Label(dialog, text="Notes:", font=("Segoe UI", 11)).pack(anchor="w", padx=20, pady=(10, 0))
        notes = scrolledtext.ScrolledText(dialog, font=("Segoe UI", 11), width=50, height=5)
        notes.pack(padx=20, pady=5, fill="both", expand=True)

        def save():
            med_list = []
            for line in medicines.get("1.0", "end").strip().split("\n"):
                if line.strip():
                    parts = line.split("|")
                    med_list.append({
                        "name": parts[0].strip(),
                        "dosage": parts[1].strip() if len(parts) > 1 else "",
                        "duration": parts[2].strip() if len(parts) > 2 else ""
                    })

            self.dm.add_prescription(
                customer.get(),
                doctor.get(),
                med_list,
                notes.get("1.0", "end").strip()
            )
            messagebox.showinfo("Success", "Prescription saved!")
            dialog.destroy()
            self.show_prescriptions()

        tk.Button(dialog, text="Save Prescription", font=("Segoe UI", 12, "bold"), 
                 bg="#9b59b6", fg="white", padx=30, command=save).pack(pady=20)

    # ==================== REPORTS ====================
    def show_reports(self):
        self.clear_main()

        tk.Label(self.main_frame, text="Reports & Analytics", font=("Segoe UI", 24, "bold"), 
                bg="#f0f4f8", fg="#2c3e50").pack(anchor="w", pady=(0, 20))

        # Summary Cards
        cards = tk.Frame(self.main_frame, bg="#f0f4f8")
        cards.pack(fill="x", pady=10)

        total_sales = len(self.dm.data["sales"])
        total_revenue = sum(s["total"] for s in self.dm.data["sales"])
        total_items = sum(sum(i["qty"] for i in s["items"]) for s in self.dm.data["sales"])

        stats = [
            ("Total Sales", str(total_sales), "#3498db"),
            ("Total Revenue", f"${total_revenue:,.2f}", "#27ae60"),
            ("Items Sold", str(total_items), "#9b59b6"),
            ("Avg Sale", f"${total_revenue/total_sales:.2f}" if total_sales else "$0.00", "#f39c12")
        ]

        for title, value, color in stats:
            card = tk.Frame(cards, bg=color, padx=30, pady=20)
            card.pack(side="left", fill="both", expand=True, padx=10)
            tk.Label(card, text=title, font=("Segoe UI", 12), bg=color, fg="white").pack()
            tk.Label(card, text=value, font=("Segoe UI", 24, "bold"), bg=color, fg="white").pack()

        # Sales by Date
        tk.Label(self.main_frame, text="Sales History", font=("Segoe UI", 16, "bold"), 
                bg="#f0f4f8", fg="#2c3e50").pack(anchor="w", pady=(30, 10))

        tree = ttk.Treeview(self.main_frame, columns=("ID", "Date", "Customer", "Items", "Total", "Payment"), 
                           show="headings", height=15)
        tree.pack(fill="both", expand=True)

        for col in ["ID", "Date", "Customer", "Items", "Total", "Payment"]:
            tree.heading(col, text=col)
            tree.column(col, width=150)

        for sale in reversed(self.dm.data["sales"]):
            tree.insert("", "end", values=(
                sale["id"], sale["date"], sale["customer"], 
                len(sale["items"]), f"${sale['total']:.2f}", sale["payment_method"]
            ))

    # ==================== SETTINGS ====================
    def show_settings(self):
        self.clear_main()

        tk.Label(self.main_frame, text="Settings", font=("Segoe UI", 24, "bold"), 
                bg="#f0f4f8", fg="#2c3e50").pack(anchor="w", pady=(0, 20))

        frame = tk.Frame(self.main_frame, bg="white", padx=30, pady=30)
        frame.pack(fill="x")

        tk.Label(frame, text="Low Stock Threshold:", font=("Segoe UI", 12), bg="white").pack(anchor="w")
        threshold = tk.Entry(frame, font=("Segoe UI", 12), width=20)
        threshold.insert(0, str(self.dm.data["settings"]["low_stock_threshold"]))
        threshold.pack(anchor="w", pady=5)

        def save():
            try:
                self.dm.data["settings"]["low_stock_threshold"] = int(threshold.get())
                self.dm.save_data()
                messagebox.showinfo("Success", "Settings saved!")
                self.update_stats()
            except:
                messagebox.showerror("Error", "Invalid threshold value")

        tk.Button(frame, text="Save Settings", font=("Segoe UI", 12, "bold"), bg="#2980b9", 
                 fg="white", padx=30, command=save).pack(pady=20)

        # Backup
        tk.Label(frame, text="Data Backup", font=("Segoe UI", 14, "bold"), bg="white").pack(anchor="w", pady=(20, 10))
        tk.Label(frame, text="Data is automatically saved to pharmacy_data.json", 
                font=("Segoe UI", 10), bg="white", fg="#666").pack(anchor="w")

    def logout(self):
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.root.destroy()
            main()

    def load_sample_data(self):
        if not self.dm.get_medicines():
            sample_meds = [
                ("MED0001", "Paracetamol 500mg", "Pain Relief", 150, 5.99, "PharmaCorp", "2027-06-15", "For fever and pain"),
                ("MED0002", "Amoxicillin 250mg", "Antibiotics", 45, 12.50, "MediSupply", "2026-12-20", "Bacterial infections"),
                ("MED0003", "Ibuprofen 400mg", "Pain Relief", 8, 8.99, "HealthPlus", "2027-03-10", "Anti-inflammatory"),
                ("MED0004", "Cetirizine 10mg", "Allergy", 0, 6.75, "AllergyCare", "2026-08-30", "Antihistamine"),
                ("MED0005", "Metformin 500mg", "Diabetes", 200, 15.00, "DiaboCare", "2028-01-15", "Blood sugar control"),
                ("MED0006", "Amlodipine 5mg", "Cardiac", 12, 18.50, "HeartMed", "2026-11-05", "Blood pressure"),
                ("MED0007", "Omeprazole 20mg", "Gastric", 75, 9.99, "GastroHealth", "2027-09-20", "Acid reflux"),
                ("MED0008", "Vitamin D3 1000IU", "Supplements", 300, 11.25, "VitaPlus", "2028-05-15", "Bone health"),
                ("MED0009", "Insulin Glargine", "Diabetes", 5, 45.00, "DiaboCare", "2026-07-10", "Long-acting insulin"),
                ("MED0010", "Salbutamol Inhaler", "Respiratory", 25, 22.00, "RespiCare", "2027-04-25", "Asthma relief")
            ]
            for med in sample_meds:
                self.dm.add_medicine(*med)

# ==================== MAIN ====================
def main():
    root = tk.Tk()

    def on_login(username):
        app_root = tk.Tk()
        PharmacyApp(app_root, username)
        app_root.mainloop()

    LoginWindow(root, on_login)
    root.mainloop()

if __name__ == "__main__":
    main()