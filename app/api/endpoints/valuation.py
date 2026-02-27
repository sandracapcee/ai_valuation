from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.redis import get_redis
from app.schemas.property import PropertyIn, ValuationResponse
from app.models.property import PropertySnapshot, ValuationResult
from app.services.ingestion import ingestion_service
from app.services.valuation import valuation_service
import json

router = APIRouter()

@router.post("/valuate", response_model=ValuationResponse)
async def valuate_property(
    property_in: PropertyIn,
    db: Session = Depends(get_db),
    redis = Depends(get_redis)
):
    url = str(property_in.url)
    url_hash = ingestion_service.generate_url_hash(url)
    
    # Check cache first
    cached_data = await redis.get(f"valuation:{url_hash}")
    if cached_data:
        return json.loads(cached_data)

    # Check database for existing snapshot
    snapshot = db.query(PropertySnapshot).filter(PropertySnapshot.url_hash == url_hash).first()
    
    if not snapshot:
        # Ingest property
        ingested_data = await ingestion_service.ingest_property(url)
        snapshot = PropertySnapshot(
            url_hash=url_hash,
            url=url,
            price=ingested_data.price,
            location=ingested_data.location,
            area=ingested_data.area,
            bedrooms=ingested_data.bedrooms,
            raw_data=ingested_data.raw_data
        )
        db.add(snapshot)
        db.commit()
        db.refresh(snapshot)

    # Calculate valuation
    valuation_data = await valuation_service.compute_valuation(snapshot)
    
    # Check if valuation already exists for this snapshot
    valuation = db.query(ValuationResult).filter(ValuationResult.snapshot_id == snapshot.id).first()
    if not valuation:
        valuation = ValuationResult(
            snapshot_id=snapshot.id,
            **valuation_data
        )
        db.add(valuation)
        db.commit()
        db.refresh(valuation)

    response = ValuationResponse(snapshot=snapshot, valuation=valuation)
    
    # Store in cache with TTL (1 hour)
    await redis.setex(
        f"valuation:{url_hash}",
        3600,
        response.json()
    )
    
    return response
wrapper_router = APIRouter()
wrapper_router.include_router(router, prefix="/api")
