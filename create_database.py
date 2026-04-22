import sqlite3

# Connect to database
conn = sqlite3.connect('flowers_store.db')
cursor = conn.cursor()

# Create Categories table
cursor.execute('''
CREATE TABLE IF NOT EXISTS Categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
''')

# Create Flowers table
cursor.execute('''
CREATE TABLE IF NOT EXISTS Flowers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category_id INTEGER,
    price REAL,
    description TEXT,
    FOREIGN KEY (category_id) REFERENCES Categories(id)
)
''')

# Insert mock data into Categories
categories = [
    ('Seasonal',),
    ('Tropical',),
    ('Wildflowers',)
]
cursor.executemany('INSERT INTO Categories (name) VALUES (?)', categories)

# Insert mock data into Flowers
flowers = [
    ('Rose', 1, 10.99, 'Beautiful red rose'),
    ('Orchid', 2, 25.50, 'Exotic orchid'),
    ('Sunflower', 3, 5.00, 'Bright yellow sunflower'),
    ('Tulip', 1, 8.75, 'Colorful tulip'),
    ('Hibiscus', 2, 12.00, 'Vibrant hibiscus')
]
cursor.executemany('INSERT INTO Flowers (name, category_id, price, description) VALUES (?, ?, ?, ?)', flowers)

# Commit and close
conn.commit()
conn.close()

print("Database created successfully!")