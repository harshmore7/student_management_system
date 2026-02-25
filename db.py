import mysql.connector
from mysql.connector import Error

def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="your_password_here",
            database="student_db"
        )

        if connection.is_connected():
            return connection

    except Error as e:
        print("\n❌ Database Connection Failed!")
        print("Reason:", e)
        return None