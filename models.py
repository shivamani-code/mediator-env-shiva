from pydantic import BaseModel, Field
from enum import Enum

class MediatorAction(str, Enum):
    REJECT = "REJECT"
    PARTIAL_REFUND = "PARTIAL_REFUND"
    FULL_REFUND = "FULL_REFUND"
    STORE_CREDIT = "STORE_CREDIT"

class MediatorObservation(BaseModel):
    customer_message: str = Field(..., description="The text of the complaint.")
    order_value: float = Field(..., description="The price of the original item.")
    loyalty_score: int = Field(..., ge=1, le=10, description="1 to 10 (10 = VIP customer).")
    evidence_description: str = Field(..., description="A text summary of the 'photo proof' provided.")
    remaining_budget: float = Field(..., description="Current float value of the daily wallet.")

class MediatorReward(BaseModel):
    reward: float = Field(..., ge=0.0, le=1.0, description="Calculated reward from 0.0 to 1.0")

