con = sqlite3.connect("shop.db")

cursor = con.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(255) NOT NULL,
    price FLOAT NOT NULL,
    discount INTEGER NOT NULL,
    date_of_birth DATE,
    date_of_death DATE,
p_count INTEGER NOT NULL DEFAULT 0
);
""")