
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os

from database.db_connection import connect_database
from pages.rental_management import open_rental_management
from pages.return_asset import open_return_asset
from reports.report_page import open_report_page

root = tk.Tk()
root.title("RentWise - Smart Rental Asset Management")
root.geometry("1100x700")
root.configure(bg="#f1f5f9")

BLUE = "#2563eb"
DARK = "#1e293b"
WHITE = "#ffffff"
BG = "#f1f5f9"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")


def clear_window():
    for widget in root.winfo_children():
        widget.destroy()


# Dashboard
def dashboard():
    clear_window()

    sidebar = tk.Frame(root, bg=DARK, width=220)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    tk.Label(
        sidebar, text="RentWise",
        font=("Arial", 24, "bold"),
        bg=DARK, fg=WHITE
    ).pack(pady=30)

    tk.Label(
        sidebar, text="ADMIN PANEL",
        font=("Arial", 11, "bold"),
        bg=DARK, fg="#94a3b8"
    ).pack(pady=10)

    content = tk.Frame(root, bg=BG)
    content.pack(side="left", fill="both", expand=True)

    tk.Label(
        content, text="Dashboard",
        font=("Arial", 26, "bold"),
        bg=BG, fg=DARK
    ).pack(anchor="w", padx=30, pady=(20, 5))

    tk.Label(
        content, text="Manage All Your Rental Assets",
        font=("Arial", 12),
        bg=BG, fg="#64748b"
    ).pack(anchor="w", padx=30)

    # Dashboard Statistics

    stats_frame = tk.Frame(content, bg=BG)
    stats_frame.pack(fill="x", padx=20, pady=15)

    total_assets = 0
    total_rentals = 0
    active_rentals = 0
    returned_rentals = 0

    connection = connect_database()

    if connection:
        cursor = None
        try:
            cursor = connection.cursor()

            cursor.execute("SELECT COUNT(*) FROM assets")
            total_assets = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM rentals")
            total_rentals = cursor.fetchone()[0]

            cursor.execute(
                "SELECT COUNT(*) FROM rentals WHERE status = %s",
                ("Rented",)
            )
            active_rentals = cursor.fetchone()[0]

            cursor.execute(
                "SELECT COUNT(*) FROM rentals WHERE status = %s",
                ("Returned",)
            )
            returned_rentals = cursor.fetchone()[0]

        except Exception as error:
            messagebox.showerror("Dashboard Error", str(error))

        finally:
            if cursor:
                cursor.close()
            connection.close()

    statistics = [
        ("Total Assets", total_assets, BLUE),
        ("Total Rentals", total_rentals, "#7c3aed"),
        ("Active Rentals", active_rentals, "#ea580c"),
        ("Returned Rentals", returned_rentals, "#16a34a")
    ]

    for index, (title, value, color) in enumerate(statistics):

        card = tk.Frame(
            stats_frame,
            bg=WHITE,
            padx=15,
            pady=15,
            highlightbackground="#cbd5e1",
            highlightthickness=1
        )

        card.grid(
            row=0,
            column=index,
            padx=7,
            pady=5,
            sticky="nsew"
        )

        tk.Label(
            card,
            text=title,
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg="#64748b"
        ).pack()

        tk.Label(
            card,
            text=str(value),
            font=("Arial", 25, "bold"),
            bg=WHITE,
            fg=color
        ).pack(pady=5)

        stats_frame.grid_columnconfigure(index, weight=1)


    tk.Label(
        content, text="ASSET CATEGORIES",
        font=("Arial", 16, "bold"),
        bg=BG, fg=DARK
    ).pack(anchor="w", padx=30, pady=20)

    categories = [
        ("Electronics", "Laptop, Camera, TV, Projector", "electronics.png"),
        ("Vehicles", "Bike, Car, Van, Bicycle", "vehicles.png"),
        ("Properties", "House, Room, Shop", "properties.png"),
        ("Event Equipment", "Chair, Table, Speaker", "events.png"),
        ("Tools & Machinery", "Generator, Drilling Machine", "tools.png"),
        ("Other Categories", "Custom Rental Assets", "other.png")
    ]

    card_frame = tk.Frame(content, bg=BG)
    card_frame.pack(fill="both", expand=True, padx=20, pady=5)

    for index, (name, description, image_name) in enumerate(categories):

        card = tk.Frame(
            card_frame,
            bg=WHITE,
            width=240,
            height=230,
            highlightbackground="#cbd5e1",
            highlightthickness=1
        )

        card.grid(
            row=index // 3,
            column=index % 3,
            padx=10,
            pady=10,
            sticky="nsew"
        )

        card.grid_propagate(False)

        image_path = os.path.join(ASSETS_DIR, image_name)

        try:
            original_image = Image.open(image_path)
            original_image = original_image.resize(
                (100, 75), Image.Resampling.LANCZOS
            )

            category_image = ImageTk.PhotoImage(original_image)

            image_label = tk.Label(
                card,
                image=category_image,
                bg=WHITE
            )

            image_label.image = category_image
            image_label.pack(pady=(8, 3))

        except Exception as error:
            tk.Label(
                card,
                text="Image Not Found",
                bg=WHITE,
                fg="red"
            ).pack(pady=20)

            print("Image Error:", error)

        tk.Label(
            card,
            text=name,
            font=("Arial", 14, "bold"),
            bg=WHITE,
            fg=BLUE
        ).pack(pady=3)

        tk.Label(
            card,
            text=description,
            font=("Arial", 9),
            bg=WHITE,
            fg="#64748b"
        ).pack(pady=3)

        tk.Button(
            card,
            text="Open Category",
            bg=BLUE,
            fg=WHITE,
            font=("Arial", 9, "bold"),
            command=lambda category=name: category_page(category)
        ).pack(pady=5)

    for column in range(3):
        card_frame.grid_columnconfigure(column, weight=1)

    for row in range(2):
        card_frame.grid_rowconfigure(row, weight=1)

    tk.Button(
        sidebar,
        text="Logout",
        bg="#dc2626",
        fg=WHITE,
        font=("Arial", 12, "bold"),
        command=login_page
    ).pack(side="bottom", pady=30)
    tk.Button(
        sidebar,
        text="Return Asset",
        bg="#16a34a",
        fg=WHITE,
        font=("Arial", 11, "bold"),
        command=open_return_asset
    ).pack(side="bottom", pady=10)
    tk.Button(
        sidebar,
        text="Rental Management",
        bg=BLUE,
        fg=WHITE,
        font=("Arial", 11, "bold"),
        command=open_rental_management
    ).pack(side="bottom", pady=10)
    tk.Button(
        sidebar,
        text="Reports",
        bg="#7c3aed",
        fg=WHITE,
        font=("Arial", 11, "bold"),
        command=open_report_page
    ).pack(side="bottom", pady=10)

# View All Assets Page
def view_all_assets(category):
    clear_window()

    tk.Label(
        root,
        text="All Rental Assets",
        font=("Arial", 26, "bold"),
        bg=BG,
        fg=DARK
    ).pack(pady=20)

    table_frame = tk.Frame(root, bg=WHITE)
    table_frame.pack(fill="both", expand=True, padx=30, pady=15)

    columns = (
        "ID", "Name", "Category",
        "Price", "Quantity", "Description"
    )

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for column in columns:
        tree.heading(column, text=column)
        tree.column(column, width=150, anchor="center")

    tree.pack(fill="both", expand=True)

    connection = connect_database()

    if connection:
        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT asset_id, asset_name, category,
                       rental_price, quantity, description
                FROM assets
                WHERE category = %s
                AND asset_status = 'Active'
            """, (category,))

            records = cursor.fetchall()

            for record in records:
                tree.insert("", "end", values=record)

        except Exception as error:
            messagebox.showerror("Database Error", str(error))

        finally:
            if cursor:
                cursor.close()
            connection.close()

    def edit_asset():
        selected_item = tree.selection()

        if not selected_item:
            messagebox.showwarning(
                "Select Asset",
                "Please select an asset to edit."
            )
            return

        asset_data = tree.item(selected_item[0], "values")
        asset_id = asset_data[0]

        edit_window = tk.Toplevel(root)
        edit_window.title("Edit Asset")
        edit_window.geometry("450x450")
        edit_window.configure(bg=BG)

        tk.Label(
            edit_window,
            text="Edit Asset Details",
            font=("Arial", 20, "bold"),
            bg=BG,
            fg=DARK
        ).pack(pady=20)

        form = tk.Frame(edit_window, bg=WHITE, padx=20, pady=20)
        form.pack()

        tk.Label(form, text="Asset Name", bg=WHITE).grid(
            row=0, column=0, pady=10, sticky="w"
        )

        name_entry = tk.Entry(form, width=25)
        name_entry.grid(row=0, column=1, pady=10)
        name_entry.insert(0, asset_data[1])

        tk.Label(form, text="Rental Price", bg=WHITE).grid(
            row=1, column=0, pady=10, sticky="w"
        )

        price_entry = tk.Entry(form, width=25)
        price_entry.grid(row=1, column=1, pady=10)
        price_entry.insert(0, asset_data[3])

        tk.Label(form, text="Quantity", bg=WHITE).grid(
            row=2, column=0, pady=10, sticky="w"
        )

        quantity_entry = tk.Entry(form, width=25)
        quantity_entry.grid(row=2, column=1, pady=10)
        quantity_entry.insert(0, asset_data[4])

        tk.Label(form, text="Description", bg=WHITE).grid(
            row=3, column=0, pady=10, sticky="nw"
        )

        description_entry = tk.Text(
            form, width=25, height=4
        )
        description_entry.grid(row=3, column=1, pady=10)
        description_entry.insert("1.0", asset_data[5] or "")

        def update_asset():
            new_name = name_entry.get().strip()
            new_price = price_entry.get().strip()
            new_quantity = quantity_entry.get().strip()
            new_description = description_entry.get(
                "1.0", "end"
            ).strip()

            if not new_name or not new_price or not new_quantity:
                messagebox.showwarning(
                    "Missing Details",
                    "Please fill all required fields."
                )
                return

            try:
                price = float(new_price)
                quantity = int(new_quantity)

                if price <= 0 or quantity <= 0:
                    raise ValueError

            except ValueError:
                messagebox.showerror(
                    "Invalid Input",
                    "Enter valid positive Price and Quantity."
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
                    SET asset_name = %s,
                        rental_price = %s,
                        quantity = %s,
                        description = %s
                    WHERE asset_id = %s
                """, (
                    new_name,
                    price,
                    quantity,
                    new_description,
                    asset_id
                ))

                connection.commit()

                messagebox.showinfo(
                    "Success",
                    "Asset updated successfully!"
                )

                edit_window.destroy()
                view_all_assets(category)

            except Exception as error:
                connection.rollback()
                messagebox.showerror("Update Error", str(error))

            finally:
                if cursor:
                    cursor.close()
                connection.close()

        tk.Button(
            form,
            text="UPDATE ASSET",
            bg=BLUE,
            fg=WHITE,
            font=("Arial", 11, "bold"),
            command=update_asset
        ).grid(row=4, column=1, pady=15)

    tk.Button(
        root,
        text="Edit Asset",
        bg=BLUE,
        fg=WHITE,
        font=("Arial", 11, "bold"),
        command=edit_asset
    ).pack(pady=5)

    def delete_selected_asset():

        selected_item = tree.selection()

        if not selected_item:
            messagebox.showwarning(
                "Select Asset",
                "Please select an asset."
            )
            return

        asset_data = tree.item(selected_item[0], "values")
        asset_id = asset_data[0]
        asset_name = asset_data[1]

        connection = connect_database()

        if connection is None:
            return

        cursor = None

        try:
            cursor = connection.cursor()

            # Check rental history
            cursor.execute(
                "SELECT COUNT(*) FROM rentals WHERE asset_id = %s",
                (asset_id,)
            )

            rental_count = cursor.fetchone()[0]

            if rental_count > 0:
                confirm = messagebox.askyesno(
                    "Deactivate Asset",
                    f"{asset_name} has rental history.\n"
                    "Do you want to make it Inactive?"
                )

                if not confirm:
                    return

                cursor.execute(
                    "UPDATE assets SET asset_status = %s WHERE asset_id = %s",
                    ("Inactive", asset_id)
                )

                success_message = "Asset deactivated successfully!"

            else:
                confirm = messagebox.askyesno(
                    "Confirm Delete",
                    f"Are you sure you want to delete {asset_name}?"
                )

                if not confirm:
                    return

                cursor.execute(
                    "DELETE FROM assets WHERE asset_id = %s",
                    (asset_id,)
                )

                success_message = "Asset deleted successfully!"

            connection.commit()

            messagebox.showinfo("Success", success_message)

        except Exception as error:
            connection.rollback()
            messagebox.showerror("Error", str(error))

        finally:
            if cursor:
                cursor.close()
            connection.close()

        view_all_assets(category)


    

    tk.Button(
        root,
        text="Delete Asset",
        bg="#dc2626",
        fg=WHITE,
        font=("Arial", 11, "bold"),
        command=delete_selected_asset
    ).pack(pady=5)


    tk.Button(
        root,
        text="Back",
        font=("Arial", 12, "bold"),
        bg=DARK,
        fg=WHITE,
        command=lambda: category_page(category)
    ).pack(pady=10)



# Category Page
def category_page(category):
    clear_window()

    tk.Label(
        root,
        text=category,
        font=("Arial", 28, "bold"),
        bg=BG,
        fg=DARK
    ).pack(pady=50)

    tk.Label(
        root,
        text="Manage " + category + " Rental Assets",
        font=("Arial", 14),
        bg=BG
    ).pack(pady=10)

    tk.Button(
        root,
        text="Add New Asset",
        font=("Arial", 13, "bold"),
        bg=BLUE,
        fg=WHITE,
        width=20,
        command=lambda: add_asset_page(category)
    ).pack(pady=30)

    tk.Button(
        root,
        text="View All Assets",
        font=("Arial", 13, "bold"),
        bg="#16a34a",
        fg=WHITE,
        width=20,
        command=lambda: view_all_assets(category)
    ).pack(pady=15)

    tk.Button(
        root,
        text="Back to Dashboard",
        font=("Arial", 12, "bold"),
        bg=DARK,
        fg=WHITE,
        command=dashboard
    ).pack(pady=30)


# Add New Asset Page
def add_asset_page(category):
    clear_window()

    tk.Label(
        root,
        text="Add New Asset",
        font=("Arial", 26, "bold"),
        bg=BG,
        fg=DARK
    ).pack(pady=20)

    form = tk.Frame(root, bg=WHITE, padx=35, pady=20)
    form.pack()

    tk.Label(
        form,
        text="Asset Name",
        font=("Arial", 11, "bold"),
        bg=WHITE
    ).grid(row=0, column=0, sticky="w", pady=8)

    name_entry = tk.Entry(form, font=("Arial", 12), width=35)
    name_entry.grid(row=0, column=1, pady=8)

    tk.Label(
        form,
        text="Category",
        font=("Arial", 11, "bold"),
        bg=WHITE
    ).grid(row=1, column=0, sticky="w", pady=8)

    category_entry = tk.Entry(form, font=("Arial", 12), width=35)
    category_entry.grid(row=1, column=1, pady=8)
    category_entry.insert(0, category)
    category_entry.config(state="readonly")

    tk.Label(
        form,
        text="Rental Price Per Day (₹)",
        font=("Arial", 11, "bold"),
        bg=WHITE
    ).grid(row=2, column=0, sticky="w", pady=8)

    price_entry = tk.Entry(form, font=("Arial", 12), width=35)
    price_entry.grid(row=2, column=1, pady=8)

    tk.Label(
        form,
        text="Available Quantity",
        font=("Arial", 11, "bold"),
        bg=WHITE
    ).grid(row=3, column=0, sticky="w", pady=8)

    quantity_entry = tk.Entry(form, font=("Arial", 12), width=35)
    quantity_entry.grid(row=3, column=1, pady=8)

    tk.Label(
        form,
        text="Description",
        font=("Arial", 11, "bold"),
        bg=WHITE
    ).grid(row=4, column=0, sticky="nw", pady=8)

    description_entry = tk.Text(
        form,
        font=("Arial", 11),
        width=35,
        height=4
    )

    description_entry.grid(row=4, column=1, pady=8)

    def save_asset():

        asset_name = name_entry.get().strip()
        price = price_entry.get().strip()
        quantity = quantity_entry.get().strip()
        description = description_entry.get("1.0", "end").strip()

        if not asset_name or not price or not quantity:
            messagebox.showwarning(
                "Missing Details",
                "Please fill Asset Name, Price and Quantity."
            )
            return

        try:
            rental_price = float(price)
            available_quantity = int(quantity)

            if rental_price <= 0 or available_quantity <= 0:
                messagebox.showwarning(
                    "Invalid Details",
                    "Price and Quantity must be greater than zero."
                )
                return

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Enter a valid number for Price and Quantity."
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
                asset_name,
                category,
                rental_price,
                available_quantity,
                description
            )

            cursor.execute(query, values)
            connection.commit()

            messagebox.showinfo(
                "Success",
                "Asset saved successfully!"
            )

            category_page(category)

        except Exception as error:
            connection.rollback()
            messagebox.showerror("Save Error", str(error))

        finally:
            if cursor:
                cursor.close()

            connection.close()

    tk.Button(
        form,
        text="SAVE ASSET",
        font=("Arial", 12, "bold"),
        bg=BLUE,
        fg=WHITE,
        width=20,
        command=save_asset
    ).grid(row=5, column=1, pady=15)

    tk.Button(
        root,
        text="Back",
        font=("Arial", 11, "bold"),
        bg=DARK,
        fg=WHITE,
        command=lambda: category_page(category)
    ).pack(pady=15)


# Login Function
def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "admin123":
        dashboard()

    else:
        messagebox.showerror(
            "Login Error",
            "Invalid Username or Password"
        )


# Login Page
def login_page():
    clear_window()

    frame = tk.Frame(
        root,
        bg=WHITE,
        padx=50,
        pady=40
    )

    frame.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(
        frame,
        text="RentWise",
        font=("Arial", 30, "bold"),
        fg=BLUE,
        bg=WHITE
    ).pack(pady=10)

    tk.Label(
        frame,
        text="Admin Login",
        font=("Arial", 16),
        bg=WHITE
    ).pack(pady=15)

    global username_entry, password_entry

    tk.Label(
        frame,
        text="Username",
        bg=WHITE
    ).pack(anchor="w")

    username_entry = tk.Entry(
        frame,
        font=("Arial", 12),
        width=30
    )

    username_entry.pack(pady=10)

    tk.Label(
        frame,
        text="Password",
        bg=WHITE
    ).pack(anchor="w")

    password_entry = tk.Entry(
        frame,
        font=("Arial", 12),
        width=30,
        show="*"
    )

    password_entry.pack(pady=10)

    tk.Button(
        frame,
        text="LOGIN",
        font=("Arial", 12, "bold"),
        bg=BLUE,
        fg=WHITE,
        width=25,
        command=login
    ).pack(pady=20)


# Start Application
login_page()
root.mainloop()
