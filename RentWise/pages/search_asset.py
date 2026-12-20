
import tkinter as tk
from tkinter import ttk, messagebox
from database.db_connection import connect_database


def open_search_asset():
    root = tk.Tk()
    root.title("RentWise - Search Assets")
    root.geometry("900x600")
    root.configure(bg="#f1f5f9")

    title = tk.Label(
        root,
        text="Search & Filter Assets",
        font=("Arial", 22, "bold"),
        bg="#f1f5f9",
        fg="#1e293b"
    )
    title.pack(pady=20)

    search_frame = tk.Frame(root, bg="#f1f5f9")
    search_frame.pack(pady=10)

    tk.Label(
        search_frame,
        text="Asset Name:",
        font=("Arial", 12),
        bg="#f1f5f9"
    ).grid(row=0, column=0, padx=5)

    search_entry = tk.Entry(search_frame, font=("Arial", 12), width=25)
    search_entry.grid(row=0, column=1, padx=5)

    tk.Label(
        search_frame,
        text="Category:",
        font=("Arial", 12),
        bg="#f1f5f9"
    ).grid(row=0, column=2, padx=5)

    category_box = ttk.Combobox(
        search_frame,
        values=["All", "Electronics", "Events", "Other"],
        state="readonly",
        font=("Arial", 11),
        width=15
    )
    category_box.set("All")
    category_box.grid(row=0, column=3, padx=5)

    columns = ("asset_id", "asset_name", "category")

    tree = ttk.Treeview(root, columns=columns, show="headings")

    tree.heading("asset_id", text="Asset ID")
    tree.heading("asset_name", text="Asset Name")
    tree.heading("category", text="Category")

    tree.column("asset_id", width=100)
    tree.column("asset_name", width=300)
    tree.column("category", width=200)

    tree.pack(fill="both", expand=True, padx=20, pady=20)

    def search_assets():
        for item in tree.get_children():
            tree.delete(item)

        conn = connect_database()

        if conn:
            cursor = conn.cursor()

            name = search_entry.get().strip()
            category = category_box.get()

            query = """
                SELECT asset_id, asset_name, category
                FROM assets
                WHERE asset_name LIKE %s
            """

            values = [f"%{name}%"]

            if category != "All":
                query += " AND category = %s"
                values.append(category)

            cursor.execute(query, tuple(values))

            rows = cursor.fetchall()

            for row in rows:
                tree.insert("", "end", values=row)

            cursor.close()
            conn.close()

            if not rows:
                messagebox.showinfo(
                    "Search Result",
                    "No assets found!"
                )

    search_btn = tk.Button(
        search_frame,
        text="Search",
        font=("Arial", 11, "bold"),
        bg="#2563eb",
        fg="white",
        command=search_assets
    )
    search_btn.grid(row=0, column=4, padx=10)

    def reset_search():
        search_entry.delete(0, tk.END)
        category_box.set("All")
        search_assets()

    reset_btn = tk.Button(
        search_frame,
        text="Reset",
        font=("Arial", 11, "bold"),
        command=reset_search
    )
    reset_btn.grid(row=0, column=5, padx=5)

    search_assets()
    root.mainloop()


if __name__ == "__main__":
    open_search_asset()
