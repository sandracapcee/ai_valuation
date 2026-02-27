import secrets
from typing import Dict, Any
from app.models.property import PropertySnapshot, ValuationResult

class ValuationService:
    AREA_BENCHMARKS = {
        "Dubai Marina": {"psf": 1750.0, "yield": 7.5, "appreciation": 8.0},
        "Downtown Dubai": {"psf": 2200.0, "yield": 6.8, "appreciation": 12.0},
        "Business Bay": {"psf": 1450.0, "yield": 8.2, "appreciation": 7.0},
        "Palm Jumeirah": {"psf": 3500.0, "yield": 5.5, "appreciation": 15.0},
        "JBR": {"psf": 1600.0, "yield": 7.2, "appreciation": 6.0},
        "Dubai Hills": {"psf": 1650.0, "yield": 7.8, "appreciation": 10.0},
        "Expo City": {"psf": 1400.0, "yield": 8.5, "appreciation": 9.0},
        "Ajman": {"psf": 750.0, "yield": 9.0, "appreciation": 4.0},
        "Al Helio": {"psf": 550.0, "yield": 9.5, "appreciation": 3.0},
        "The Oasis": {"psf": 1500.0, "yield": 6.5, "appreciation": 11.0},
        "Default": {"psf": 1200.0, "yield": 7.0, "appreciation": 5.0}
    }

    @classmethod
    def get_area_data(cls, location: str) -> Dict[str, float]:
        loc_lower = (location or "").lower()
        for area_name, data in cls.AREA_BENCHMARKS.items():
            if area_name.lower() in loc_lower or loc_lower in area_name.lower():
                return data
        return cls.AREA_BENCHMARKS["Default"]

    async def compute_valuation(self, snapshot: PropertySnapshot) -> Dict[str, Any]:
        from app.services.location import location_service
        
        area_data = self.get_area_data(snapshot.location or "")
        benchmark_psf = area_data["psf"]
        
        # Get live data from OpenStreetMap
        external_context = await location_service.get_nearby_amenities(snapshot.location or "")
        importance_bonus = float(external_context.get("importance", 0.5)) * 10
        
        # Simple computation: Area * Benchmark (with a +/- 10% range)
        base_valuation = (snapshot.area or 0) * benchmark_psf
        if base_valuation == 0 and snapshot.price:
            base_valuation = snapshot.price * 0.95 # Fallback if area is missing
            
        estimated_low = base_valuation * 0.95
        estimated_high = base_valuation * 1.05
        
        # Projected 1-year ROI = Appreciation + Rental Yield
        # Adjust ROI slightly based on area importance from OSM
        rental_yield = area_data["yield"]
        appreciation = area_data["appreciation"] + (importance_bonus / 10)
        projected_roi = appreciation + rental_yield
        
        # Risk level based on price-to-benchmark ratio
        risk_level = "Low"
        if snapshot.price and base_valuation > 0:
            ratio = snapshot.price / base_valuation
            if ratio > 1.2:
                risk_level = "High"
            elif ratio > 1.1:
                risk_level = "Medium"

        return {
            "estimated_value_low": estimated_low,
            "estimated_value_high": estimated_high,
            "price_per_sqft": benchmark_psf,
            "projected_roi": round(projected_roi, 1),
            "rental_yield": round(rental_yield, 1),
            "risk_level": risk_level,
            "confidence_score": min(95, 76 + int(importance_bonus)),
            "share_token": secrets.token_urlsafe(16)
        }

valuation_service = ValuationService()
