import sqlite3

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

while True:
    action = input("Введите действие: ")

    match action:
        case "1" | "showall":
            cursor.execute("SELECT * FROM Products")
            for row in cursor.fetchall():
                for col in row:
                    print(col, end='\t')
                print()
        case "2" | "new":
            name = input("Введите название продукта: ")
            price = input("Введите цену продукта: ")
            discount = input("Введите скидку на продукт: ")

            dob = None
            dod = None
            if input("Желеаете ли добавить срок годности (Да)").lower() == "да":
                dob = input("Введите дату производства продукта: ")
                dod = input("Введите дату конца срока годности продукта: ")

            cursor.execute("""
                INSERT INTO Products(name, price, discount, date_of_birth, date_of_death)
                VALUES (?, ?, ?, ?, ?);
            """, (name, price, discount, dob, dod))
            con.commit()
        case "3" | "add":
            add_produkt = input("введите продукт -")
            add_count = int(input("ведите количество товара - "))
            cursor.execute(f"update products set p_count = p_count + {add_count} where name = '{add_produkt}' ")
            con.commit()
        case "4" | "buy":
            buy_product = input("Выбрать товар - ")
            buy_amount = int(input("Ведите количество товара - "))
            cursor.execute(f"SELECT price, discount, p_count FROM products WHERE name = '{buy_product}';")
            buy_list = cursor.fetchall()


            if buy_amount <= buy_list[0][2]:
                print(f"Цена покупки - {(buy_list[0][0] - ((buy_list[0][0]*buy_list[0][1])/100))*buy_amount} ")
                cursor.execute(f"UPDATE products SET p_count = p_count - {buy_amount} WHERE name = '{buy_product}';")
                con.commit()
                print(buy_list)
            else:
                print("Нет столько товара.")
        case "5":
            all = 0
            while True:
                buy_product = input("Выбрать товар - ")
                buy_amount = int(input("Ведите количество товара - "))

                cursor.execute(f"SELECT price, discount, p_count FROM products WHERE name = '{buy_product}';")
                buy_list = cursor.fetchall()
                if buy_amount <= buy_list[0][2]:
                    all += (buy_list[0][0] - ((buy_list[0][0] * buy_list[0][1]) / 100)) * buy_amount
                    cursor.execute(
                        f"UPDATE products SET p_count = p_count - {buy_amount} WHERE name = '{buy_product}';")
                    con.commit()
                    print(buy_list)
                else:
                    print("Нет столько товара.")
                us = input("Продолжить? Введите exit чтобы выйти ")
                if us.lower() == "exit":
                    print(f"Цена покупки - {all}")
                    break
                else:
                    continue






        case _:
            print("Неверное действие")
            break
