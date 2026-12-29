import psycopg2
from getpass import getpass

try:
    password = getpass("Enter PostgreSQL password: ")

    connection = psycopg2.connect(
        host="localhost",
        port="5432",
        database="supplychainiq",
        user="postgres",
        password=password
    )

    print("\nPostgreSQL connection successful!")

    cursor = connection.cursor()
    cursor.execute("SELECT current_database(), current_schema();")

    result = cursor.fetchone()

    print("Database:", result[0])
    print("Schema:", result[1])

    cursor.close()
    connection.close()

    print("Connection closed successfully!")

except psycopg2.Error as error:
    print("Connection failed:", error)