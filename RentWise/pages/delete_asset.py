
import tkinter as tk
from tkinter import ttk, messagebox
from database.db_connection import connect_database


def open_delete_asset():
    root = tk.Tk()
    root.title("RentWise - Delete Asset")
    root.geometry("700x500")
    root.configure(bg="#f1f5f9")

    title = tk.Label(
        root,
        text="Delete Asset",
        font=("Arial", 22, "bold"),
        bg="#f1f5f9",
        fg="#1e293b"
    )
    title.pack(pady=20)

    columns = ("asset_id", "asset_name", "category")

    tree = ttk.Treeview(root, columns=columns, show="headings")

    tree.heading("asset_id", text="Asset ID")
    tree.heading("asset_name", text="Asset Name")
    tree.heading("category", text="Category")

    tree.pack(fill="both", expand=True, padx=20, pady=10)

    def load_assets():
        for item in tree.get_children():
            tree.delete(item)

        conn = connect_database()
        if conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT asset_id, asset_name, category FROM assets"
            )

            for row in cursor.fetchall():
                tree.insert("", "end", values=row)

            cursor.close()
            conn.close()

    def delete_asset():
        selected = tree.selection()

        if not selected:
            messagebox.showwarning(
                "Warning", "Please select an asset"
            )
            return

        values = tree.item(selected[0], "values")
        asset_id = values[0]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this asset?"
        )

        if confirm:
            conn = connect_database()

            if conn:
                cursor = conn.cursor()
                cursor.execute(
                    "DELETE FROM assets WHERE asset_id = %s",
                    (asset_id,)
                )
                conn.commit()
                cursor.close()
                conn.close()

                messagebox.showinfo(
                    "Success", "Asset Deleted Successfully!"
                )
                load_assets()

    delete_btn = tk.Button(
        root,
        text="Delete Selected Asset",
        font=("Arial", 12, "bold"),
        bg="#dc2626",
        fg="white",
        command=delete_asset
    )
    delete_btn.pack(pady=15)

    load_assets()
    root.mainloop()


if __name__ == "__main__":
    open_delete_asset()
