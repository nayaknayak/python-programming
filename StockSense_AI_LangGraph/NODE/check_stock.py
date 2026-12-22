from Database.Fetch_record import get_product_by_name
from State.state import InventoryState


def check_stock(state: InventoryState)->InventoryState:
    product_details = get_product_by_name(state["product_name"])
    print("All Details :::::",product_details)
    if  state.get("requested_qty")is None:
        return {
            "response":"There is no requested Quantity ",
        }
    if product_details.get("available_qty") is None:
        return {"response":"There is no avalability for this product Quantity ",}
    if state.get("requested_qty") <= 0:
        return {"response": "Invalid requested quantity"}

    if product_details.get("available_qty") == 0:
        return {"response": "Product is out of stock"}
    if product_details:
        if product_details["available_qty"] > 0 and state["requested_qty"]> 0:
            if state["requested_qty"] > product_details["available_qty"]:
                shortage_stock = state["requested_qty"] - product_details["available_qty"]
                return {
                    "response":f"Insufficient stock. Shortage of {shortage_stock} meters."
                }
            else :
                return {"response": (f"sufficient stock !!!Requested quantity is {state['requested_qty']} meters and available quantity is {product_details["available_qty"]} meters"
                       f" after deduction available quantity is { product_details["available_qty"] - state["requested_qty"]} meters""")}

if __name__ == "__main__":
    state={
        "product_name": "Cotton",
        "requested_qty": 400,
    }
    msg=check_stock(state)
    print("Message :::",msg)

