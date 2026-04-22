import sqlite3

# Connect to database
conn = sqlite3.connect('flowers_store.db')
cursor = conn.cursor()

# Query Categories
print("Categories:")
cursor.execute('SELECT * FROM Categories')
categories = cursor.fetchall()
for cat in categories:
    print(f"ID: {cat[0]}, Name: {cat[1]}")

print("\nFlowers:")
cursor.execute('SELECT * FROM Flowers')
flowers = cursor.fetchall()
for flower in flowers:
    print(f"ID: {flower[0]}, Name: {flower[1]}, Category ID: {flower[2]}, Price: {flower[3]}, Description: {flower[4]}")

# Close connection
conn.close()