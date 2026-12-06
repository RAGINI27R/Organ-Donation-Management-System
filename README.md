# Organ Donation Management System

## Project Overview
The Organ Donation Management System is a Python and MySQL-based application developed to manage organ donor information and maintain donor records efficiently. It provides a structured way to register donors, store their details, and manage donation-related information.

## Features
- Add and register new donors
- Store donor personal and contact details
- Manage blood groups and organs available for donation
- View and manage donor records
- Update donor availability status
- Store and retrieve donor information using MySQL

## Technologies Used
- **Programming Language:** Python
- **Database:** MySQL
- **Database Connectivity:** MySQL Connector
- **Development Environment:** Visual Studio Code

## Database Details

Database name: `organ_donation_system`

Donor information includes:
- Full Name
- Age
- Blood Group
- Organ to Donate
- Phone Number
- City
- Donor Status (Alive / Deceased)

## Project Structure

```text
Organ-Donation-Management-System/
│
├── app.py
├── main.py
├── gui.py
├── gui_app.py
├── CREATE DATABASE organ_donation_system.sql
├── Donor Table.sql
└── README.md
```

*Adjust this structure to match the actual files you upload.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/RAGINI27R/Organ-Donation-Management-System.git
```

### 2. Navigate to the Project Folder

```bash
cd Organ-Donation-Management-System
```

### 3. Install Required Package

```bash
pip install mysql-connector-python
```

### 4. Configure MySQL
- Install and start MySQL Server.
- Create the `organ_donation_system` database.
- Execute the provided SQL scripts to create the required tables.
- Configure your MySQL connection details in the Python application.

### 5. Run the Application

Run the appropriate Python entry-point file:

```bash
python gui_app.py
```

If your main application uses a different entry-point file, replace `gui_app.py` accordingly.

## Project Objective
To simplify donor information management through a Python-based application integrated with a MySQL database, demonstrating practical knowledge of Python programming, database connectivity, and CRUD operations.

## Author
Developed as an academic DBMS project.
