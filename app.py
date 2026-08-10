import os
import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def get_db_connection():
    """Establish and return a connection to the MySQL database using environment variables."""
    host = os.getenv("DB_HOST", "localhost")
    port = int(os.getenv("DB_PORT", 3306))
    user = os.getenv("DB_USER", "root")
    password = os.getenv("DB_PASSWORD", "")
    database = os.getenv("DB_NAME", "studentdb")

    return mysql.connector.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        database=database,
        autocommit=True
    )


def Add():
    stuid = e1.get().strip()
    stuname = e2.get().strip()
    stuage = e3.get().strip()
    city = e4.get().strip()

    if not stuid or not stuname:
        messagebox.showwarning("Warning", "Student ID and Name are required!")
        return

    try:
        mysqldb = get_db_connection()
        mycursor = mysqldb.cursor()

        sql = "INSERT INTO student_info (Stud_id, Name, Age, City) VALUES (%s, %s, %s, %s)"
        val = (stuid, stuname, stuage, city)
        mycursor.execute(sql, val)

        messagebox.showinfo("Information", "Student Record inserted successfully.")

        e1.delete(0, tk.END)
        e2.delete(0, tk.END)
        e3.delete(0, tk.END)
        e4.delete(0, tk.END)
        e1.focus_set()

        show()

    except Exception as e:
        messagebox.showerror("Database Error", str(e))
    finally:
        if 'mysqldb' in locals() and mysqldb.is_connected():
            mycursor.close()
            mysqldb.close()


def Update():
    stuid = e1.get().strip()
    stuname = e2.get().strip()
    stuage = e3.get().strip()
    city = e4.get().strip()

    if not stuid:
        messagebox.showwarning("Warning", "Please enter a Student ID to update.")
        return

    try:
        mysqldb = get_db_connection()
        mycursor = mysqldb.cursor()

        sql = "UPDATE student_info SET Name=%s, Age=%s, City=%s WHERE Stud_id=%s"
        val = (stuname, stuage, city, stuid)
        mycursor.execute(sql, val)

        messagebox.showinfo("Information", "Student Record updated successfully.")

        e1.delete(0, tk.END)
        e2.delete(0, tk.END)
        e3.delete(0, tk.END)
        e4.delete(0, tk.END)
        e1.focus_set()

        show()

    except Exception as e:
        messagebox.showerror("Database Error", str(e))
    finally:
        if 'mysqldb' in locals() and mysqldb.is_connected():
            mycursor.close()
            mysqldb.close()


def Read():
    stuid = e1.get().strip()

    if not stuid:
        messagebox.showwarning("Warning", "Please enter a Student ID to search.")
        return

    try:
        mysqldb = get_db_connection()
        mycursor = mysqldb.cursor()

        sql = "SELECT Stud_id, Name, Age, City FROM student_info WHERE Stud_id = %s"
        mycursor.execute(sql, (stuid,))
        records = mycursor.fetchone()

        e1.delete(0, tk.END)
        e2.delete(0, tk.END)
        e3.delete(0, tk.END)
        e4.delete(0, tk.END)

        if records:
            e1.insert(0, records[0])
            e2.insert(0, records[1])
            e3.insert(0, records[2])
            e4.insert(0, records[3])
        else:
            messagebox.showwarning("Not Found", "No student found with that ID.")

        e1.focus_set()

    except Exception as e:
        messagebox.showerror("Database Error", str(e))
    finally:
        if 'mysqldb' in locals() and mysqldb.is_connected():
            mycursor.close()
            mysqldb.close()


def Delete():
    stuid = e1.get().strip()

    if not stuid:
        messagebox.showwarning("Warning", "Please enter a Student ID to delete.")
        return

    try:
        mysqldb = get_db_connection()
        mycursor = mysqldb.cursor()

        sql = "DELETE FROM student_info WHERE Stud_id = %s"
        mycursor.execute(sql, (stuid,))

        messagebox.showinfo("Information", "Student Record deleted successfully.")

        e1.delete(0, tk.END)
        e2.delete(0, tk.END)
        e3.delete(0, tk.END)
        e4.delete(0, tk.END)
        e1.focus_set()

        show()

    except Exception as e:
        messagebox.showerror("Database Error", str(e))
    finally:
        if 'mysqldb' in locals() and mysqldb.is_connected():
            mycursor.close()
            mysqldb.close()


def show():
    try:
        mysqldb = get_db_connection()
        mycursor = mysqldb.cursor()

        for child in listdisplay.get_children():
            listdisplay.delete(child)

        mycursor.execute("SELECT Stud_id, Name, Age, City FROM student_info")
        records = mycursor.fetchall()

        for record in records:
            listdisplay.insert("", "end", values=record)

    except Exception as e:
        messagebox.showerror("Database Error", str(e))
    finally:
        if 'mysqldb' in locals() and mysqldb.is_connected():
            mycursor.close()
            mysqldb.close()


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("800x500")
    root.title("Student Information System")

    tk.Label(root, text="Student Information", fg="blue", font=("Calibri", 30)).place(x=300, y=5)
    tk.Label(root, text="If you want to update or delete a record,", fg="black", font=("Calibri", 12)).place(x=300, y=60)
    tk.Label(root, text="then enter the Student ID and click the Read button.", fg="black", font=("Calibri", 12)).place(x=300, y=80)

    tk.Label(root, text="Student ID").place(x=10, y=10)
    tk.Label(root, text="Name").place(x=10, y=50)
    tk.Label(root, text="Age").place(x=10, y=90)
    tk.Label(root, text="City").place(x=10, y=130)

    e1 = tk.Entry(root)
    e1.place(x=140, y=10)

    e2 = tk.Entry(root)
    e2.place(x=140, y=50)

    e3 = tk.Entry(root)
    e3.place(x=140, y=90)

    e4 = tk.Entry(root)
    e4.place(x=140, y=130)

    tk.Button(root, text="Add", command=Add, height=3, width=13).place(x=30, y=160)
    tk.Button(root, text="Read", command=Read, height=3, width=13).place(x=140, y=160)
    tk.Button(root, text="Update", command=Update, height=3, width=13).place(x=250, y=160)
    tk.Button(root, text="Delete", command=Delete, height=3, width=13).place(x=360, y=160)
    tk.Button(root, text="Refresh", command=show, height=3, width=13).place(x=470, y=160)

    cols = ('Student_id', 'Name', 'Age', 'City')
    listdisplay = ttk.Treeview(root, columns=cols, show='headings')

    for col in cols:
        listdisplay.heading(col, text=col)

    listdisplay.place(x=10, y=250, width=770, height=220)

    show()
    root.mainloop()
