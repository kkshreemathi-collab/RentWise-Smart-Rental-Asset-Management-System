
import tkinter as tk
from tkinter import ttk, messagebox
from database.db_connection import connect_database


def open_view_assets():

    root = tk.Tk()
    root.title("RentWise - View All Assets")
    root.geometry("1100x600")
    root.configure(bg="#f1f5f9")

    title = tk.Label(
        root,
        text="View All Assets",
        font=("Arial", 24, "bold"),
        bg="#f1f5f9",
        fg="#1e293b"
    )
    title.pack(pady=20)

    frame = tk.Frame(root, bg="white", padx=20, pady=20)
    frame.pack(fill="both", expand=True, padx=25, pady=10)

    columns = (
        "asset_id",
        "asset_name",
        "category",
        "rental_price",
        "quantity",
        "description"
    )

    table = ttk.Treeview(
        frame,
        columns=columns,
        show="headings"
    )

    table.heading("asset_id", text="Asset ID")
    table.heading("asset_name", text="Asset Name")
    table.heading("category", text="Category")
    table.heading("rental_price", text="Rental Price")
    table.heading("quantity", text="Quantity")
    table.heading("description", text="Description")

    table.column("asset_id", width=80, anchor="center")
    table.column("asset_name", width=180)
    table.column("category", width=130)
    table.column("rental_price", width=120)
    table.column("quantity", width=100)
    table.column("description", width=250)

    scrollbar = ttk.Scrollbar(
        frame,
        orient="vertical",
        command=table.yview
    )

    table.configure(yscrollcommand=scrollbar.set)

    table.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    def load_assets():

        for item in table.get_children():
            table.delete(item)

        connection = connect_database()

        if connection is None:
            return

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                SELECT asset_id, asset_name, category,
                rental_price, quantity, description
                FROM assets
            """

            cursor.execute(query)

            records = cursor.fetchall()

            for record in records:
                table.insert("", "end", values=record)

            if not records:
                messagebox.showinfo(
                    "Information",
                    "No Assets Found"
                )

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                str(e)
            )

        finally:
            if cursor is not None:
                cursor.close()

            connection.close()

    refresh_button = tk.Button(
        root,
        text="Refresh Assets",
        command=load_assets,
        bg="#2563eb",
        fg="white",
        font=("Arial", 12, "bold"),
        width=20,
        height=2,
        cursor="hand2"
    )
    refresh_button.pack(pady=15)

    load_assets()

    root.mainloop()


if __name__ == "__main__":
    open_view_assets()
