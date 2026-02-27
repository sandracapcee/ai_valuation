from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base

class PropertySnapshot(Base):
    __tablename__ = "property_snapshots"

    id = Column(Integer, primary_key=True, index=True)
    url_hash = Column(String, unique=True, index=True, nullable=False)
    url = Column(String, nullable=False)
    price = Column(Float)
    location = Column(String)
    area = Column(Float)
    bedrooms = Column(Integer)
    raw_data = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    valuations = relationship("ValuationResult", back_populates="snapshot")

class ValuationResult(Base):
    __tablename__ = "valuation_results"

    id = Column(Integer, primary_key=True, index=True)
    snapshot_id = Column(Integer, ForeignKey("property_snapshots.id"))
    share_token = Column(String, unique=True, index=True, nullable=False)
    estimated_value_low = Column(Float)
    estimated_value_high = Column(Float)
    price_per_sqft = Column(Float)
    projected_roi = Column(Float)      # Projected 1-year ROI in percentage
    rental_yield = Column(Float)       # Rental yield in percentage
    risk_level = Column(String)        # Low, Medium, High
    confidence_score = Column(Integer, default=76)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    snapshot = relationship("PropertySnapshot", back_populates="valuations")
