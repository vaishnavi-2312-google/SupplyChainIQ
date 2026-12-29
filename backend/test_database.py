from database import get_db_connection

try:
    connection = get_db_connection()

    cursor = connection.cursor()
    cursor.execute("SELECT current_database(), current_schema();")

    result = cursor.fetchone()

    print("Database connection successful!")
    print("Database:", result[0])
    print("Schema:", result[1])

    cursor.close()
    connection.close()

except Exception as error:
    print("Connection test failed:", error)