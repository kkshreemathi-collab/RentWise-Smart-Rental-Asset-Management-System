
import tkinter as tk
from tkinter import ttk, messagebox
from database.db_connection import connect_database


def open_rental_management():

    root = tk.Toplevel()
    root.title("RentWise - Rental Management")
    root.geometry("850x650")
    root.configure(bg="#f1f5f9")

    title = tk.Label(
        root,
        text="Rental Management",
        font=("Arial", 24, "bold"),
        bg="#f1f5f9",
        fg="#1e293b"
    )
    title.pack(pady=20)

    form = tk.Frame(root, bg="white", padx=30, pady=20)
    form.pack(padx=30, fill="x")

    tk.Label(form, text="Customer Name", bg="white").grid(
        row=0, column=0, sticky="w", pady=8
    )
    customer_entry = tk.Entry(form, width=35)
    customer_entry.grid(row=0, column=1, pady=8)

    tk.Label(form, text="Phone Number", bg="white").grid(
        row=1, column=0, sticky="w", pady=8
    )
    phone_entry = tk.Entry(form, width=35)
    phone_entry.grid(row=1, column=1, pady=8)

    tk.Label(form, text="Select Asset", bg="white").grid(
        row=2, column=0, sticky="w", pady=8
    )
    asset_box = ttk.Combobox(
        form, width=32, state="readonly"
    )
    asset_box.grid(row=2, column=1, pady=8)

    tk.Label(form, text="Quantity", bg="white").grid(
        row=3, column=0, sticky="w", pady=8
    )
    quantity_entry = tk.Entry(form, width=35)
    quantity_entry.grid(row=3, column=1, pady=8)

    tk.Label(form, text="Start Date (YYYY-MM-DD)", bg="white").grid(
        row=4, column=0, sticky="w", pady=8
    )
    start_entry = tk.Entry(form, width=35)
    start_entry.grid(row=4, column=1, pady=8)

    tk.Label(form, text="Return Date (YYYY-MM-DD)", bg="white").grid(
        row=5, column=0, sticky="w", pady=8
    )
    return_entry = tk.Entry(form, width=35)
    return_entry.grid(row=5, column=1, pady=8)

    tk.Label(form, text="Rental Amount (₹)", bg="white").grid(
        row=6, column=0, sticky="w", pady=8
    )
    amount_entry = tk.Entry(form, width=35)
    amount_entry.grid(row=6, column=1, pady=8)

    assets = {}

    def load_assets():
        connection = connect_database()

        if connection is None:
            return

        cursor = None

        try:
            cursor = connection.cursor()
          
            cursor.execute("""
                SELECT asset_id, asset_name, quantity
                FROM assets
                WHERE quantity > 0
                AND asset_status = 'Active'
            """)

            records = cursor.fetchall()

            assets.clear()
            asset_box["values"] = []

            for asset_id, name, quantity in records:
                display = f"{asset_id} - {name} (Available: {quantity})"
                assets[display] = (asset_id, quantity)

            asset_box["values"] = list(assets.keys())

        except Exception as error:
            messagebox.showerror("Database Error", str(error))

        finally:
            if cursor:
                cursor.close()
            connection.close()

    def save_rental():

        customer = customer_entry.get().strip()
        phone = phone_entry.get().strip()
        selected_asset = asset_box.get()
        quantity = quantity_entry.get().strip()
        start_date = start_entry.get().strip()
        return_date = return_entry.get().strip()
        amount = amount_entry.get().strip()

        if not all([
            customer, phone, selected_asset,
            quantity, start_date, return_date, amount
        ]):
            messagebox.showwarning(
                "Warning",
                "Please fill all fields."
            )
            return

        try:
            from datetime import date

            qty = int(quantity)
            rental_amount = float(amount)
            start = date.fromisoformat(start_date)
            end = date.fromisoformat(return_date)

            if qty <= 0 or rental_amount <= 0 or end < start:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Check quantity, amount and dates."
            )
            return

        asset_id, available_quantity = assets[selected_asset]

        if qty > available_quantity:
            messagebox.showerror(
                "Quantity Error",
                "Not enough assets available."
            )
            return

        connection = connect_database()

        if connection is None:
            return

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE assets
                SET quantity = quantity - %s
                WHERE asset_id = %s AND quantity >= %s
            """, (qty, asset_id, qty))

            if cursor.rowcount != 1:
                raise Exception("Asset quantity is no longer available.")

            cursor.execute("""
                INSERT INTO rentals
                (asset_id, customer_name, phone, quantity,
                 start_date, return_date, rental_amount, status)
                VALUES (%s, %s, %s, %s, %s, %s, %s, 'Rented')
            """, (
                asset_id, customer, phone, qty,
                start_date, return_date, rental_amount
            ))

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Rental saved successfully!"
            )

            customer_entry.delete(0, tk.END)
            phone_entry.delete(0, tk.END)
            asset_box.set("")
            quantity_entry.delete(0, tk.END)
            start_entry.delete(0, tk.END)
            return_entry.delete(0, tk.END)
            amount_entry.delete(0, tk.END)

            load_assets()

        except Exception as error:
            connection.rollback()
            messagebox.showerror("Rental Error", str(error))

        finally:
            if cursor:
                cursor.close()
            connection.close()

    tk.Button(
        form,
        text="SAVE RENTAL",
        command=save_rental,
        bg="#2563eb",
        fg="white",
        font=("Arial", 12, "bold"),
        width=20,
        height=2
    ).grid(row=7, column=1, pady=20)

    load_assets()


if __name__ == "__main__":
    window = tk.Tk()
    window.withdraw()
    open_rental_management()
    window.mainloop()
