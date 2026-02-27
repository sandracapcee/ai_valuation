from pydantic import BaseModel, HttpUrl
from typing import Optional, Dict, Any
from datetime import datetime

class PropertyIn(BaseModel):
    url: HttpUrl

class PropertySnapshotBase(BaseModel):
    url: str
    price: Optional[float] = None
    location: Optional[str] = None
    area: Optional[float] = None
    bedrooms: Optional[int] = None
    raw_data: Optional[Dict[str, Any]] = None

class PropertySnapshotCreate(PropertySnapshotBase):
    url_hash: str

class PropertySnapshotOut(PropertySnapshotBase):
    id: int
    url_hash: str
    created_at: datetime

    class Config:
        from_attributes = True

class ValuationResultBase(BaseModel):
    estimated_value_low: float
    estimated_value_high: float
    price_per_sqft: float
    projected_roi: float
    rental_yield: float
    risk_level: str
    confidence_score: int
    share_token: str

class ValuationResultCreate(ValuationResultBase):
    snapshot_id: int

class ValuationResultOut(ValuationResultBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class ValuationResponse(BaseModel):
    snapshot: PropertySnapshotOut
    valuation: ValuationResultOut
