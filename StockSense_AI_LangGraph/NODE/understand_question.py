from pydantic import BaseModel
from typing import Literal
from State.state import InventoryState


class QuestionDetails(BaseModel):
    intent:Literal["inventory","general","clarify"]
    product_name:str
    requested_qty:int


def understand_question(state:InventoryState) -> InventoryState:
    question = state["question"]

    prompt = f"""
    You are a textile inventory assistant.

    Analyze the user question and extract the following:

    1. intent:
       - inventory: Stock-related question
       - general: General question
       - clarify: Inventory question without a product name

    2. product_name:
       Extract the product name.

    3. requested_qty:
       Extract the requested quantity in meters.

    Return null for missing information.
    Do not invent any values.

    User question: {question}
    """





