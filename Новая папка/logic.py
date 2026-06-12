class Warehouse:
    """Склад для хранения товаров.

    Класс управляет коллекцией товаров, присваивая каждому уникальный ID.
    Позволяет добавлять, обновлять, удалять товары и отслеживать позиции с низким запасом.
    """

    def __init__(self):
        """Инициализирует пустой склад.

        Создаёт словарь для хранения товаров и счётчик ID,
        который начинается с 1.
        """
        self.items = {}
        self.id_counter = 1

    def add_item(self, name, category, stock):
        """Добавляет новый товар на склад.

        Args:
            name (str): Название товара.
            category (str): Категория товара.
            stock (int): Начальное количество товара на складе.

        Returns:
            int: Уникальный ID добавленного товара.

        Raises:
            ValueError: Если имя пустое, категория пустая или количество меньше нуля.
        """
        if not name.strip() or stock < 0 or not category:
            error_msg = "Имя, категория не могут быть пустыми, а количество должно быть неотрицательным"
            print(f"[ОШИБКА] {error_msg}")  # Вывод в консоль
            raise ValueError(error_msg)
        self.items[self.id_counter] = {"name": name, "category": category, "stock": stock}
        self.id_counter += 1
        return self.id_counter - 1

    def update_stock(self, item_id, amount):
        """Обновляет количество товара на складе.

        Количество изменяется на указанную величину (может быть положительной или отрицательной).

        Args:
            item_id (int): ID товара, запас которого нужно обновить.
            amount (int): Величина изменения запаса (положительная или отрицательная).

        Returns:
            int: Новое количество товара на складе после обновления.

        Raises:
            KeyError: Если товара с указанным ID не существует.
            ValueError: Если величина изменения количества меньше или равна нулю.
        """
        if item_id not in self.items:
            error_msg = f"Товар с ID {item_id} не найден"
            print(f"[ОШИБКА] {error_msg}")
            raise KeyError(error_msg)
        if amount <= 0:
            error_msg = "Величина изменения количества должна быть положительной"
            print(f"[ОШИБКА] {error_msg}")
            raise ValueError(error_msg)

        self.items[item_id]["stock"] += amount
        return self.items[item_id]["stock"]

    def get_low_stock(self, threshold):
        """Возвращает список товаров с запасом ниже заданного порога.

        Args:
            threshold (int): Пороговое значение запаса.

        Returns:
            list[dict]: Список словарей с информацией о товарах,
                у которых количество на складе меньше `threshold`.
                Каждый словарь содержит ключи 'name', 'category' и 'stock'.

        Raises:
            ValueError: Если порог отрицательный.
        """
        if threshold < 0:
            error_msg = "Порог запаса не может быть отрицательным"
            print(f"[ОШИБКА] {error_msg}")
            raise ValueError(error_msg)
        return [item for item in self.items.values() if item["stock"] < threshold]

    def delete_item(self, item_id):
        """Удаляет товар со склада по его ID.

        Args:
            item_id (int): ID товара, который нужно удалить.

        Returns:
            bool: Всегда возвращает True после успешного удаления.

        Raises:
            KeyError: Если товара с указанным ID не существует.
        """
        if item_id not in self.items:
            error_msg = f"Товар с ID {item_id} не найден"
            print(f"[ОШИБКА] {error_msg}")
            raise KeyError(error_msg)

        del self.items[item_id]
        return True

warehouse = Warehouse()

warehouse.add_item("cake", "food", 12)
warehouse.add_item("bread", "food", 0)
warehouse.add_item("pizza", "food", 0)
warehouse.add_item("donut", "food", 0)
print(warehouse.get_low_stock(1))
