
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict


class SupervisorDecision(BaseModel):
    """Structured routing decision from the supervisor."""

    model_config = ConfigDict(extra="forbid")

    next_agent: Literal[
        "marketing",
        "sales",
        "operations",
        "owner_approval",
        "finish"
    ]

    reason: str = Field(min_length=1)


class SalesDecision(BaseModel):
    """Classify and extract information from staff requests."""

    model_config = ConfigDict(extra="forbid")

    intent: Literal[
        "faq",
        "price",
        "availability",
        "reorder",
        "clarification",
        "unsupported"
    ]

    staff_name: str | None = None
    item: str | None = None
    quantity: int | None = None


class ReorderRequest(BaseModel):
    """Validated synthetic pharmacy reorder."""

    model_config = ConfigDict(
        extra="forbid",
        frozen=True
    )

    request_id: str = Field(min_length=1)
    staff_name: str = Field(min_length=1)
    item: str = Field(min_length=1)

    quantity: int = Field(gt=0, le=1000)
    unit_price: int = Field(gt=0)

    @property
    def total(self) -> int:
        return self.quantity * self.unit_price


class MarketingOutput(BaseModel):
    """Draft promotional content for owner review."""

    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=1)
    content: str = Field(min_length=1)

    channel: Literal[
        "whatsapp",
        "instagram",
        "email",
        "general"
    ] = "general"


class OwnerDecision(BaseModel):
    """Explicit human approval or rejection."""

    model_config = ConfigDict(extra="forbid")

    request_id: str = Field(min_length=1)
    approved: bool = Field(strict=True)


class OperationsResult(BaseModel):
    """Result of an operational action."""

    model_config = ConfigDict(extra="forbid")

    request_id: str

    status: Literal[
        "saved",
        "duplicate",
        "declined",
        "error"
    ]

    message: str
    invoice: str | None = None
