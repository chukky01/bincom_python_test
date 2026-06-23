
import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

def get_connection():
    #create and return database for use in all files
    try:
        connection = mysql.connector.connect(**DB_CONFIG)

        if connection.is_connected():
            return connection

    except Error as e:
        print(f"There was an error while connecting to database: {e}")
        return None

def close_connection(connection):
    #check whether connection is still there
    if connection is not None and connection.is_connected():
        #close it
        connection.close()
        print("Database connection has been closed.")