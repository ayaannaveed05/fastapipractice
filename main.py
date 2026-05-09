from fastapi import FastAPI

app = FastAPI()

items = []

@app.get("/")  # retrieve data
def root():
    return {"Hello": "World"}

@app.post("/items")  # create new item
def create_item(item: str):
    items.append(item)
    return items

@app.get("/items/{item_id}")  # get one item
def get_item(item_id: int) -> str:
    item = items[item_id]
    return item

@app.put("/items/{item_id}")  # update item
def update_item(item_id: int, new_item: str):
    items[item_id] = new_item
    return items

@app.delete("/items/{item_id}")  # delete item
def delete_item(item_id: int):
    deleted_item = items.pop(item_id)
    return {"deleted": deleted_item, "items": items}