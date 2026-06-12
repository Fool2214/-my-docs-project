
from fastapi import FastAPI, HTTPException
from logic import Warehouse

app = FastAPI(title="Склад API")
wh = Warehouse()

@app.post("/add", summary="Добавить товар", tags=["Склад"])
def add(name: str, category: str, stock: int):
    try:

        return {"id": wh.add_item(name, category, stock)}
    except ValueError:
        raise HTTPException(status_code=404,detail="Имя, категория не могут быть пустыми, а количество должно быть неотрицательным")
@app.get("/items", summary="Все товары", tags=["Склад"])
def get_items():
    return wh.items

@app.put("/update/{item_id}", summary="Изменить остатки", tags=["Склад"])
def update(item_id: int, amount: int):
    try:
        try:
            new_stock = wh.update_stock(item_id, amount)
            return {"new_stock": new_stock}
        except ValueError:
            raise HTTPException(status_code=404, detail="Величина изменения количества должна быть положительной")
    except KeyError:
        raise HTTPException(status_code=404, detail="Товар не найден")

@app.get("/get_low/",summary="Возвращает список товаров с запасом ниже заданного порога.",tags=["Склад"])
def get_low(threshold: int):
    try:
        return wh.get_low_stock(threshold)
    except ValueError:
        raise HTTPException(status_code=404,detail="Порог запаса не может быть отрицательным")

@app.put("/delete/",summary="Удалить по индексу",tags=["Склад"])
def delete(item_id: int):
    try:
        deleted = wh.delete_item(item_id)
        return {"deleted":deleted}
    except KeyError:
        raise HTTPException(status_code=404, detail=f"Товар с ID {item_id} не найден")