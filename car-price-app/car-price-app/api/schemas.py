from typing import Literal, Optional
from pydantic import BaseModel, Field


class PredictRequest(BaseModel):
    model: str
    year: int = Field(ge=2000, le=2026)
    km: int = Field(ge=0, le=1_000_000)
    fuel: Literal["Petrol", "CNG"]


class PredictResponse(BaseModel):
    estimate_lakh: float
    estimate_pkr: int
    low_pkr: int
    high_pkr: int
    currency: str = "PKR"
    warning: Optional[str] = None
