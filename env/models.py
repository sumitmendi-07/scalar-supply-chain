from pydantic import BaseModel, Field
from typing import List, Dict, Optional

class Observation(BaseModel):
    step: int = Field(..., description="Current simulation step")
    inventory: Dict[str, int] = Field(..., description="Current stock for each part")
    balance: float = Field(..., description="Remaining cash")
    market_prices: Dict[str, Dict[str, float]] = Field(..., description="Vendor prices: {VendorID: {ItemID: Price}}")
    pending_shipments: List[Dict] = Field(..., description="Orders currently in transit")

class Action(BaseModel):
    command: str = Field(..., description="Action to take: ORDER, WAIT, or CANCEL")
    item_id: Optional[str] = None
    vendor_id: Optional[str] = None
    quantity: int = 0