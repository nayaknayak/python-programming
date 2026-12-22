from State.state import InventoryState
from Database.Fetch_record import get_product_by_name
def fetch_product(state: InventoryState)->InventoryState:
    product_details= get_product_by_name(state["product_name"])
    if product_details:
        print("Product Contains :",product_details)
        return {
            "product_id": product_details["product_id"],
            "available_qty": product_details["available_qty"],
            "unit_price": product_details["price"],
        }
    else:
        return {
            "product_id": None,
            "available_qty": None,
            "unit_price": None,
        }

if __name__ == "__main__":
    state={
        "product_name":"Cotton",
    }
    resultofProduct=fetch_product(state)
    print(resultofProduct)
