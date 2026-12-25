from langgraph.graph import StateGraph,START,END
from State.state import InventoryState
from NODE.fetch_product import fetch_product
from NODE.check_stock import check_stock
from dotenv import load_dotenv

load_dotenv()

# Initialize graph
graph = StateGraph(InventoryState)

# Register nodes
graph.add_node("fetch_product", fetch_product)
graph.add_node("check_stock", check_stock)

# Connect nodes
graph.add_edge(START, "fetch_product")
graph.add_edge("fetch_product", "check_stock")
graph.add_edge("check_stock", END)

# Compile graph
app = graph.compile()


if __name__ == "__main__":

    state: InventoryState = {
        "product_name": "Cotton",
        "requested_qty": 200
    }

    result = app.invoke(state)

    print("Final State:", result)
    print("Response:", result["response"])