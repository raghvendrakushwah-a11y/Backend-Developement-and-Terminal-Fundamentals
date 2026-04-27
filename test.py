from database.connection import get_db

result = get_db("localhost", "root", "12345678", "testdb")

if result:
    print("Connection successful!")