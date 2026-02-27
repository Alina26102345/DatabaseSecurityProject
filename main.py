from db_connection import get_connection


def show_products():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products;")
    products = cursor.fetchall()

    for product in products:
        print(product)

    cursor.close()
    conn.close()


def add_product(name, price, stock):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO products (name, price, stock) VALUES (%s, %s, %s);",
        (name, price, stock)
    )

    conn.commit()
    print("Товар добавлен")

    cursor.close()
    conn.close()


if __name__ == "__main__":
    print("1 - Показать товары")
    print("2 - Добавить товар")

    choice = input("Выберите действие: ")

    if choice == "1":
        show_products()
    elif choice == "2":
        name = input("Название: ")
        price = float(input("Цена: "))
        stock = int(input("Количество: "))
        add_product(name, price, stock)