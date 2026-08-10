# Student Information System

A desktop GUI application built with Python, Tkinter, and MySQL for managing student records efficiently. The application follows production security best practices by decoupling environment credentials from the codebase.

---

## Features

- **Add Student**: Insert new student records (ID, Name, Age, City).
- **Read/Search Student**: Query details of a specific student by Student ID.
- **Update Student**: Modify existing student attributes.
- **Delete Student**: Remove student records from the database.
- **Tabular Display**: Dynamic `ttk.Treeview` table displaying real-time database records.
- **Secure Configuration**: Uses `python-dotenv` to keep database passwords out of version control.

---

## Repository Structure

```text
├── app.py                      # Standalone Python GUI application entrypoint
├── student_information.ipynb   # Jupyter Notebook implementation
├── .env                        # Local environment configuration (IGNORED BY GIT)
├── .env.example                # Template for environment variables
├── .gitignore                  # Git ignore rules for secrets & build files
└── requirements.txt            # Python dependencies
```

---

## Prerequisites & Installation

### 1. Prerequisites

- **Python 3.8+** installed on your system.
- **MySQL Server** (local or remote) running.

### 2. Clone & Install Dependencies

Clone the repository and install required Python packages:

```bash
pip install -r requirements.txt
```

---

## Database Setup

Run the following SQL commands in your MySQL client (e.g., MySQL Workbench, Command Line, or phpMyAdmin) to create the database and table schema:

```sql
-- Create Database
CREATE DATABASE IF NOT EXISTS studentdb;

-- Use Database
USE studentdb;

-- Create Table
CREATE TABLE IF NOT EXISTS student_info (
    Stud_id VARCHAR(50) PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Age INT,
    City VARCHAR(100)
);
```

---

## Environment Configuration

1. Copy the environment template file `.env.example` to create `.env`:

   ```bash
   cp .env.example .env
   ```

2. Open `.env` and set your MySQL credentials:

   ```env
   DB_HOST=localhost
   DB_PORT=3306
   DB_USER=root
   DB_PASSWORD=your_actual_mysql_password
   DB_NAME=studentdb
   ```

> [!WARNING]
> Never commit your `.env` file to version control. The `.gitignore` file is pre-configured to keep your credentials safe.

---

## Running the Application

### Option A: Standalone Python App (Recommended)

Run the Python script directly from your terminal:

```bash
python app.py
```

### Option B: Jupyter Notebook

Launch Jupyter Notebook and open `student_information.ipynb`:

```bash
jupyter notebook student_information.ipynb
```

---

## Security Best Practices Implemented

- **No Hardcoded Credentials**: Database passwords, usernames, and host details are managed strictly via environment variables (`python-dotenv`).
- **Connection Resource Cleanup**: Database cursors and connections are safely closed in `finally` blocks to prevent connection leaks.
- **Git Protection**: `.gitignore` configured to prevent accidental leakage of sensitive environment files (`.env`), Python bytecode, or IDE artifacts.
