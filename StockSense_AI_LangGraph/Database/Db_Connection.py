import mysql.connector
import os
from dotenv import load_dotenv
load_dotenv()
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_DATABASE = os.getenv("DB_DATABASE")

def get_db_connection():
    connection= mysql.connector.connect(
        host="localhost",
        port="3306",
        user="root",
        passwd=DB_PASSWORD,
        database=DB_DATABASE
    )
    if  connection.is_connected():
        db_connection = connection
        print ("Connected to MySQL database")
        return db_connection
    else:
        print("Connection failed")

connection =get_db_connection()
