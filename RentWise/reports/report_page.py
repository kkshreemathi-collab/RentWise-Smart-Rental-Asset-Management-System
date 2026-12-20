
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
from database.db_connection import connect_database

BG = "#f1f5f9"
BLUE = "#2563eb"
DARK = "#1e293b"
WHITE = "#ffffff"


def open_report_page():

    window = tk.Toplevel()
    window.title("RentWise - Reports")
    window.geometry("1100x650")
    window.configure(bg=BG)

    tk.Label(
        window,
        text="Rental Reports",
        font=("Arial", 26, "bold"),
        bg=BG,
        fg=DARK
    ).pack(pady=20)

    # Summary cards
    summary = tk.Frame(window, bg=BG)
    summary.pack(fill="x", padx=20, pady=10)

    total_label = tk.Label(
        summary, text="Total Rentals: 0",
        font=("Arial", 14, "bold"),
        bg=WHITE, padx=20, pady=20
    )
    total_label.pack(side="left", expand=True, fill="x", padx=5)

    active_label = tk.Label(
        summary, text="Active Rentals: 0",
        font=("Arial", 14, "bold"),
        bg=WHITE, padx=20, pady=20
    )
    active_label.pack(side="left", expand=True, fill="x", padx=5)

    returned_label = tk.Label(
        summary, text="Returned Rentals: 0",
        font=("Arial", 14, "bold"),
        bg=WHITE, padx=20, pady=20
    )
    returned_label.pack(side="left", expand=True, fill="x", padx=5)

    # Rental table
    table_frame = tk.Frame(window, bg=WHITE)
    table_frame.pack(fill="both", expand=True, padx=20, pady=15)

    columns = (
        "Rental ID", "Customer", "Asset",
        "Quantity", "Start Date", "Return Date",
        "Amount", "Status"
    )

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=120, anchor="center")

    tree.pack(fill="both", expand=True)

    report_records = []

    def load_reports():

        for item in tree.get_children():
            tree.delete(item)

        connection = connect_database()

        if connection is None:
            messagebox.showerror(
                "Database Error",
                "Database connection failed."
            )
            return

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    r.rental_id,
                    r.customer_name,
                    a.asset_name,
                    r.quantity,
                    r.start_date,
                    r.return_date,
                    r.rental_amount,
                    r.status
                FROM rentals r
                LEFT JOIN assets a
                ON r.asset_id = a.asset_id
                ORDER BY r.rental_id DESC
            """)

            records = cursor.fetchall()

            report_records.clear()
            report_records.extend(records)

            for record in records:
                tree.insert("", "end", values=record)

            total = len(records)

            active = sum(
                1 for r in records
                if str(r[7]).lower() == "rented"
            )

            returned = sum(
                1 for r in records
                if str(r[7]).lower() == "returned"
            )

            total_label.config(text=f"Total Rentals: {total}")
            active_label.config(text=f"Active Rentals: {active}")
            returned_label.config(
                text=f"Returned Rentals: {returned}"
            )

        except Exception as error:
            messagebox.showerror("Report Error", str(error))

        finally:
            if cursor:
                cursor.close()
            connection.close()

    def export_csv():

        if not report_records:
            messagebox.showwarning(
                "No Data",
                "No rental records available to export."
            )
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")],
            initialfile="RentWise_Report.csv"
        )

        if not file_path:
            return

        try:
            with open(
                file_path,
                "w",
                newline="",
                encoding="utf-8-sig"
            ) as file:

                writer = csv.writer(file)
                writer.writerow(columns)
                writer.writerows(report_records)

            messagebox.showinfo(
                "Success",
                "Report exported successfully!"
            )

        except Exception as error:
            messagebox.showerror("Export Error", str(error))

    # Buttons
    button_frame = tk.Frame(window, bg=BG)
    button_frame.pack(pady=10)

    tk.Button(
        button_frame,
        text="Refresh Reports",
        bg=BLUE,
        fg=WHITE,
        font=("Arial", 11, "bold"),
        command=load_reports
    ).pack(side="left", padx=10)

    tk.Button(
        button_frame,
        text="Export CSV",
        bg="#16a34a",
        fg=WHITE,
        font=("Arial", 11, "bold"),
        command=export_csv
    ).pack(side="left", padx=10)

    tk.Button(
        button_frame,
        text="Close",
        bg=DARK,
        fg=WHITE,
        font=("Arial", 11, "bold"),
        command=window.destroy
    ).pack(side="left", padx=10)

    load_reports()
