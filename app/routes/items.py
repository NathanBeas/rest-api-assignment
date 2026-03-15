from fastapi import APIRouter, HTTPException, status
from app.database import items_db
from app.schemas import ItemCreate, ItemPut, ItemPatchSold

router = APIRouter(prefix="/items", tags=["Items"])


def find_item_index(item_id: int) -> int:
    for i, item in enumerate(items_db):
        if item["id"] == item_id:
            return i
    return -1


@router.get("/{item_id}", status_code=status.HTTP_200_OK)
def get_one_item(item_id: int):
    index = find_item_index(item_id)

    if index == -1:
        raise HTTPException(status_code=404, detail="Item not found")

    return {
        "message": "Item retrieved successfully",
        "data": items_db[index]
    }


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_item(item: ItemCreate):
    new_id = max([i["id"] for i in items_db], default=0) + 1

    new_item = {
        "id": new_id,
        "name": item.name,
        "price": item.price,
        "sold": False
    }

    items_db.append(new_item)

    return {
        "message": "Item created successfully",
        "data": new_item
    }


@router.put("/{item_id}", status_code=status.HTTP_200_OK)
def replace_item(item_id: int, item: ItemPut):
    index = find_item_index(item_id)

    if index == -1:
        raise HTTPException(status_code=404, detail="Item not found")

    updated_item = {
        "id": item_id,
        "name": item.name,
        "price": item.price,
        "sold": item.sold
    }

    items_db[index] = updated_item

    return {
        "message": "Item fully updated successfully",
        "data": updated_item
    }


@router.patch("/{item_id}/mark-sold", status_code=status.HTTP_200_OK)
def patch_item_sold_status(item_id: int, sold_update: ItemPatchSold):
    index = find_item_index(item_id)

    if index == -1:
        raise HTTPException(status_code=404, detail="Item not found")

    items_db[index]["sold"] = sold_update.sold

    return {
        "message": "Item sold status updated successfully",
        "data": items_db[index]
    }


@router.delete("/{item_id}", status_code=status.HTTP_200_OK)
def delete_item(item_id: int):
    index = find_item_index(item_id)

    if index == -1:
        raise HTTPException(status_code=404, detail="Item not found")

    deleted_item = items_db.pop(index)

    return {
        "message": "Item deleted successfully",
        "data": deleted_item
    }