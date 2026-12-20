# RentWise – Smart Rental Asset Management System

## Project Overview

RentWise is a Python-based desktop application developed to manage rental assets efficiently. It helps administrators maintain asset details, manage rental records, track available quantities, and organize rental information in one place.

The application provides a simple and user-friendly graphical interface using Tkinter and stores data securely using MySQL.

## Technologies Used

- **Programming Language:** Python
- **Database:** MySQL
- **GUI Framework:** Tkinter
- **Image Processing:** Pillow (PIL)
- **Database Connectivity:** MySQL Connector for Python

## Main Features

- Dashboard for viewing asset categories.
- Add new rental assets.
- View and manage asset details.
- Manage customer rental information.
- Track rental quantities.
- Store and retrieve records using MySQL.
- User-friendly desktop interface.

## Project Modules

1. Dashboard
2. Add Asset
3. View Assets
4. Rental Management
5. Database Management

## Project Structure

```text
RentWise/
│
├── main.py
│
├── database/
│   └── db_connection.py
│
├── pages/
│   ├── add_asset.py
│   ├── view_assets.py
│   └── rental_management.py
│
├── assets/
│   ├── electronics.png
│   ├── events.png
│   ├── other.png
│   ├── properties.png
│   ├── tools.png
│   └── vehicles.png
│
└── README.md
```

*Note: Update the structure if your actual folder or file names are different.*

## Requirements

- Python 3.x
- MySQL Server 8.0
- MySQL Connector
- Pillow

## Installation

Install the required Python packages:

```bash
py -m pip install mysql-connector-python pillow
```

## Database Setup

1. Install and start MySQL Server.
2. Open MySQL Workbench.
3. Create or select the `rentwise` database.
4. Create the required tables.
5. Configure the database connection in `database/db_connection.py`.

## How to Run

1. Open the RentWise project folder.
2. Open Terminal in the project directory.
3. Make sure MySQL Server is running.
4. Execute:

```bash
py main.py
```

5. The RentWise application will open.

## Advantages

- Easy rental asset management.
- Reduces manual record maintenance.
- Organizes asset and customer information.
- Easy access to rental details.
- Simple graphical user interface.

## Future Enhancements

- Admin login authentication.
- Rental payment tracking.
- Automatic return date reminders.
- Report generation.
- Cloud database integration.

## Conclusion

RentWise provides a simple and effective solution for managing rental assets. By combining Python, Tkinter, and MySQL, the system makes rental operations easier, more organized, and efficient.

---

**Project Name:** RentWise  
**Project Type:** Desktop Application  
**Developed Using:** Python, MySQL, Tkinter