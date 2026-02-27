from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.property import ValuationResult

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/v/{share_token}", response_class=HTMLResponse)
async def get_valuation_summary(
    request: Request,
    share_token: str,
    db: Session = Depends(get_db)
):
    valuation = db.query(ValuationResult).filter(ValuationResult.share_token == share_token).first()
    if not valuation:
        raise HTTPException(status_code=404, detail="Valuation not found")
        
    return templates.TemplateResponse("valuation_summary.html", {
        "request": request,
        "valuation": valuation,
        "snapshot": valuation.snapshot
    })
