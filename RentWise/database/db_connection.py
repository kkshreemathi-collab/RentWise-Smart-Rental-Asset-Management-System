
import mysql.connector
from tkinter import messagebox


def connect_database():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Shree@300909",
            database="rentwise"
        )

        return connection

    except mysql.connector.Error as error:
        messagebox.showerror(
            "Database Error",
            str(error)
        )
        return None
