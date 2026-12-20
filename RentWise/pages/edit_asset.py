
import tkinter as tk
from tkinter import ttk, messagebox
from database.db_connection import connect_database


def open_edit_asset():

    root = tk.Tk()
    root.title("RentWise - Edit Asset")
    root.geometry("750x700")
    root.configure(bg="#f1f5f9")

    title = tk.Label(
        root,
        text="Edit Asset Details",
        font=("Arial", 22, "bold"),
        bg="#f1f5f9",
        fg="#1e293b"
    )
    title.pack(pady=20)

    form = tk.Frame(root, bg="white", padx=30, pady=25)
    form.pack(padx=30, fill="both", expand=True)

    # Select Asset
    tk.Label(
        form,
        text="Select Asset ID",
        bg="white"
    ).pack(anchor="w")

    asset_box = ttk.Combobox(
        form,
        width=47,
        state="readonly"
    )
    asset_box.pack(pady=8)

    # Asset Name
    tk.Label(form, text="Asset Name", bg="white").pack(anchor="w")
    name_entry = tk.Entry(form, width=50)
    name_entry.pack(pady=8)

    # Category
    tk.Label(form, text="Category", bg="white").pack(anchor="w")

    category_box = ttk.Combobox(
        form,
        values=["Electronics", "Events", "Vehicles", "Furniture", "Other"],
        width=47,
        state="readonly"
    )
    category_box.pack(pady=8)

    # Rental Price
    tk.Label(form, text="Rental Price", bg="white").pack(anchor="w")
    price_entry = tk.Entry(form, width=50)
    price_entry.pack(pady=8)

    # Quantity
    tk.Label(form, text="Quantity", bg="white").pack(anchor="w")
    quantity_entry = tk.Entry(form, width=50)
    quantity_entry.pack(pady=8)

    # Description
    tk.Label(form, text="Description", bg="white").pack(anchor="w")
    description_entry = tk.Text(form, width=50, height=4)
    description_entry.pack(pady=8)

    def load_asset_ids():

        connection = connect_database()

        if connection is None:
            return

        cursor = None

        try:
            cursor = connection.cursor()
            cursor.execute("SELECT asset_id FROM assets")

            records = cursor.fetchall()

            asset_box["values"] = [str(row[0]) for row in records]

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

        finally:
            if cursor is not None:
                cursor.close()
            connection.close()

    def select_asset(event=None):

        asset_id = asset_box.get()

        if not asset_id:
            return

        connection = connect_database()

        if connection is None:
            return

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                SELECT asset_name, category, rental_price,
                quantity, description
                FROM assets
                WHERE asset_id = %s
            """

            cursor.execute(query, (asset_id,))
            record = cursor.fetchone()

            if record is None:
                messagebox.showwarning("Warning", "Asset not found")
                return

            name_entry.delete(0, tk.END)
            name_entry.insert(0, record[0])

            category_box.set(record[1])

            price_entry.delete(0, tk.END)
            price_entry.insert(0, record[2])

            quantity_entry.delete(0, tk.END)
            quantity_entry.insert(0, record[3])

            description_entry.delete("1.0", tk.END)
            description_entry.insert("1.0", record[4] or "")

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

        finally:
            if cursor is not None:
                cursor.close()
            connection.close()

    asset_box.bind("<<ComboboxSelected>>", select_asset)

    def update_asset():

        asset_id = asset_box.get()
        name = name_entry.get().strip()
        category = category_box.get()
        price = price_entry.get().strip()
        quantity = quantity_entry.get().strip()
        description = description_entry.get("1.0", "end").strip()

        if not asset_id:
            messagebox.showwarning("Warning", "Please select an Asset")
            return

        if not name or not category or not price or not quantity:
            messagebox.showwarning("Warning", "Please fill all required fields")
            return

        try:
            price = float(price)
            quantity = int(quantity)

            if price <= 0 or quantity <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror("Error", "Enter valid price and quantity")
            return

        connection = connect_database()

        if connection is None:
            return

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                UPDATE assets
                SET asset_name = %s,
                    category = %s,
                    rental_price = %s,
                    quantity = %s,
                    description = %s
                WHERE asset_id = %s
            """

            values = (
                name,
                category,
                price,
                quantity,
                description,
                asset_id
            )

            cursor.execute(query, values)
            connection.commit()

            if cursor.rowcount > 0:
                messagebox.showinfo(
                    "Success",
                    "Asset Updated Successfully!"
                )
            else:
                messagebox.showinfo(
                    "Information",
                    "No changes were made"
                )

        except Exception as e:
            connection.rollback()
            messagebox.showerror("Database Error", str(e))

        finally:
            if cursor is not None:
                cursor.close()
            connection.close()

    # Update Button
    tk.Button(
        form,
        text="Update Asset",
        command=update_asset,
        bg="#2563eb",
        fg="white",
        font=("Arial", 12, "bold"),
        width=20,
        height=2,
        cursor="hand2"
    ).pack(pady=15)

    load_asset_ids()

    root.mainloop()


if __name__ == "__main__":
    open_edit_asset()
