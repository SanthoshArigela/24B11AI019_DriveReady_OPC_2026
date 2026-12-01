
from typing import Literal
from pydantic import BaseModel, Field


class ReorderRequest(BaseModel):
    """Validated synthetic pharmacy reorder request."""

    staff_name: str = Field(min_length=1)

    item: Literal[
        "bandages",
        "face masks",
        "gloves",
        "thermometers",
        "cotton rolls"
    ]

    quantity: int = Field(gt=0, le=1000)
