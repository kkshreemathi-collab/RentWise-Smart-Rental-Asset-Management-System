
import tkinter as tk
from tkinter import ttk, messagebox
from database.db_connection import connect_database


def open_add_asset():

    root = tk.Tk()
    root.title("RentWise - Add New Asset")
    root.geometry("700x750")
    root.configure(bg="#f1f5f9")
    root.resizable(False, False)

    title = tk.Label(
        root,
        text="Add New Asset",
        font=("Arial", 22, "bold"),
        bg="#f1f5f9",
        fg="#1e293b"
    )
    title.pack(pady=20)

    form = tk.Frame(
        root,
        bg="white",
        padx=30,
        pady=25
    )
    form.pack(padx=30, fill="both", expand=True)

    # Asset Name
    tk.Label(
        form, text="Asset Name",
        bg="white", font=("Arial", 11)
    ).pack(anchor="w")

    name_entry = tk.Entry(form, width=50)
    name_entry.pack(pady=8)

    # Category
    tk.Label(
        form, text="Category",
        bg="white", font=("Arial", 11)
    ).pack(anchor="w")

    category_box = ttk.Combobox(
        form,
        values=[
            "Electronics",
            "Events",
            "Vehicles",
            "Furniture",
            "Other"
        ],
        width=47,
        state="readonly"
    )
    category_box.pack(pady=8)

    # Rental Price
    tk.Label(
        form, text="Rental Price",
        bg="white", font=("Arial", 11)
    ).pack(anchor="w")

    price_entry = tk.Entry(form, width=50)
    price_entry.pack(pady=8)

    # Quantity
    tk.Label(
        form, text="Quantity",
        bg="white", font=("Arial", 11)
    ).pack(anchor="w")

    quantity_entry = tk.Entry(form, width=50)
    quantity_entry.pack(pady=8)

    # Description
    tk.Label(
        form, text="Description",
        bg="white", font=("Arial", 11)
    ).pack(anchor="w")

    description_entry = tk.Text(
        form,
        width=50,
        height=5
    )
    description_entry.pack(pady=8)

    # Save Asset Function
    def save_asset():

        name = name_entry.get().strip()
        category = category_box.get()
        price = price_entry.get().strip()
        quantity = quantity_entry.get().strip()
        description = description_entry.get(
            "1.0", "end"
        ).strip()

        if not name or not category or not price or not quantity:
            messagebox.showwarning(
                "Warning",
                "Please fill all required fields"
            )
            return

        try:
            price = float(price)
            quantity = int(quantity)

            if price <= 0 or quantity <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Error",
                "Enter valid price and quantity"
            )
            return

        connection = connect_database()

        if connection is None:
            return

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO assets
                (asset_name, category, rental_price, quantity, description)
                VALUES (%s, %s, %s, %s, %s)
            """

            values = (
                name,
                category,
                price,
                quantity,
                description
            )

            cursor.execute(query, values)
            connection.commit()

            messagebox.showinfo(
                "Success",
                "Asset Added Successfully!"
            )

            name_entry.delete(0, tk.END)
            category_box.set("")
            price_entry.delete(0, tk.END)
            quantity_entry.delete(0, tk.END)
            description_entry.delete("1.0", tk.END)

        except Exception as e:
            connection.rollback()
            messagebox.showerror(
                "Database Error",
                str(e)
            )

        finally:
            if cursor is not None:
                cursor.close()

            connection.close()

    # Save Asset Button
    save_button = tk.Button(
        form,
        text="Save Asset",
        command=save_asset,
        bg="#2563eb",
        fg="white",
        activebackground="#1d4ed8",
        activeforeground="white",
        font=("Arial", 12, "bold"),
        width=20,
        height=2,
        cursor="hand2",
        relief="flat"
    )
    save_button.pack(pady=15)

    root.mainloop()


if __name__ == "__main__":
    open_add_asset()
