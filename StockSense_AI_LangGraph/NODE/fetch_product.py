from State.state import InventoryState
from Database.Fetch_record import get_product_by_name
def fetch_product(state: InventoryState):
    product_deta    il=get_product_by_name(state["product_name"])
