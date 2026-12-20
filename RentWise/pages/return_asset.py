
import tkinter as tk
from tkinter import ttk, messagebox
from database.db_connection import connect_database


def open_return_asset():

    root = tk.Toplevel()
    root.title("RentWise - Return Asset")
    root.geometry("850x550")
    root.configure(bg="#f1f5f9")

    title = tk.Label(
        root,
        text="Return Asset",
        font=("Arial", 24, "bold"),
        bg="#f1f5f9",
        fg="#1e293b"
    )
    title.pack(pady=20)

    frame = tk.Frame(root, bg="white", padx=25, pady=20)
    frame.pack(fill="both", padx=30, pady=10)

    tk.Label(
        frame,
        text="Select Rental",
        bg="white",
        font=("Arial", 12)
    ).grid(row=0, column=0, sticky="w", pady=15)

    rental_box = ttk.Combobox(
        frame,
        width=50,
        state="readonly"
    )
    rental_box.grid(row=0, column=1, pady=15)

    rentals = {}

    def load_rentals():

        connection = connect_database()

        if connection is None:
            return

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT r.rental_id, r.customer_name,
                       a.asset_name, r.quantity
                FROM rentals r
                JOIN assets a ON r.asset_id = a.asset_id
                WHERE r.status = 'Rented'
            """)

            records = cursor.fetchall()

            rentals.clear()

            for rental_id, customer, asset, quantity in records:
                display = (
                    f"{rental_id} - {customer} - "
                    f"{asset} - Qty: {quantity}"
                )
                rentals[display] = (rental_id, quantity)

            rental_box["values"] = list(rentals.keys())

        except Exception as error:
            messagebox.showerror("Database Error", str(error))

        finally:
            if cursor:
                cursor.close()
            connection.close()

    def return_selected_asset():

        selected = rental_box.get()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select a rental."
            )
            return

        rental_id, quantity = rentals[selected]

        connection = connect_database()

        if connection is None:
            return

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT asset_id
                FROM rentals
                WHERE rental_id = %s AND status = 'Rented'
            """, (rental_id,))

            record = cursor.fetchone()

            if record is None:
                raise Exception("Rental is already returned.")

            asset_id = record[0]

            cursor.execute("""
                UPDATE rentals
                SET status = 'Returned'
                WHERE rental_id = %s AND status = 'Rented'
            """, (rental_id,))

            if cursor.rowcount != 1:
                raise Exception("Could not update rental status.")

            cursor.execute("""
                UPDATE assets
                SET quantity = quantity + %s
                WHERE asset_id = %s
            """, (quantity, asset_id))

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Asset returned successfully!"
            )

            rental_box.set("")
            load_rentals()

        except Exception as error:
            connection.rollback()
            messagebox.showerror("Return Error", str(error))

        finally:
            if cursor:
                cursor.close()
            connection.close()

    tk.Button(
        frame,
        text="RETURN ASSET",
        command=return_selected_asset,
        bg="#16a34a",
        fg="white",
        font=("Arial", 12, "bold"),
        width=20,
        height=2
    ).grid(row=1, column=1, pady=25)

    load_rentals()


if __name__ == "__main__":
    window = tk.Tk()
    window.withdraw()
    open_return_asset()
    window.mainloop()
