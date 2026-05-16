
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class Product:
    def __init__(self, name, price, qty):
        self.name = name
        self.price = price
        self.qty = qty
        self.total = price * qty

class BillingSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Billing System")
        self.root.geometry("550x500")

        self.cart = []
        self.file = "transactions.txt"

        tk.Label(root, text="Shop Billing System",
                 font=("Arial", 18, "bold")).pack(pady=10)

        frame = tk.Frame(root)
        frame.pack(pady=10)

        labels = ["Product Name", "Price", "Quantity"]
        self.entries = []

        for i, text in enumerate(labels):
            tk.Label(frame, text=text).grid(row=i, column=0, padx=5, pady=5)

            entry = tk.Entry(frame)
            entry.grid(row=i, column=1, padx=5, pady=5)

            self.entries.append(entry)

        tk.Button(frame, text="Add Product",
                  command=self.add_product).grid(row=3, columnspan=2, pady=10)

        cols = ("Name", "Price", "Qty", "Total")

        self.tree = ttk.Treeview(root, columns=cols, show="headings", height=8)

        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)

        self.tree.pack(pady=10)

        bottom = tk.Frame(root)
        bottom.pack(pady=10)

        self.total_label = tk.Label(
            bottom,
            text="Total Bill: 0"
        )

        self.total_label.pack(side=tk.LEFT)

        tk.Button(
            bottom,
            text="Generate Bill",
            command=self.generate_bill
        ).pack(side=tk.RIGHT, padx=5)

        tk.Button(
            bottom,
            text="Clear",
            command=self.clear_cart
        ).pack(side=tk.RIGHT)

    def add_product(self):
        try:
            name = self.entries[0].get()
            price = float(self.entries[1].get())
            qty = int(self.entries[2].get())

            if name == "" or price <= 0 or qty <= 0:
                raise ValueError

            product = Product(name, price, qty)

            self.cart.append(product)

            self.tree.insert(
                "",
                tk.END,
                values=(
                    product.name,
                    product.price,
                    product.qty,
                    product.total
                )
            )

            for entry in self.entries:
                entry.delete(0, tk.END)

            self.update_total()

        except:
            messagebox.showerror(
                "Error",
                "Enter valid details"
            )

    def update_total(self):
        total = sum(p.total for p in self.cart)

        self.total_label.config(
            text=f"Total Bill: {total}"
        )

    def generate_bill(self):
        if not self.cart:
            messagebox.showwarning(
                "Warning",
                "Cart is empty"
            )
            return

        total = sum(p.total for p in self.cart)

        current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        with open(self.file, "a") as file:

            file.write(f"Date and Time : {current_time}\n")

            for p in self.cart:
                file.write(
                    f"{p.name}  {p.qty}  {p.total}\n"
                )

            file.write(f"Total Bill = {total}\n\n")

        messagebox.showinfo(
            "Saved",
            "Bill saved successfully"
        )

        self.clear_cart()

    def clear_cart(self):

        self.cart.clear()

        for item in self.tree.get_children():
            self.tree.delete(item)

        self.update_total()

root = tk.Tk()

app = BillingSystem(root)

root.mainloop()