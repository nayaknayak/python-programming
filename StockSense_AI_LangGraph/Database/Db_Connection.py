import mysql.connector

def get_db_connection():
    connection= mysql.connector.connect(
        host="localhost",
        port="3306",
        user="root",
        passwd="satya123",
        database="satya"
    )
    if  connection.is_connected():
        db_connection = connection
        print ("Connected to MySQL database")
        return db_connection
    else:
        print("Connection failed")

connection =get_db_connection()
