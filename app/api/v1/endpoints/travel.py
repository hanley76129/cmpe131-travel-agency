from fastapi import APIRouter, Depends, HTTPException, Query
from app.core.amadeus_client import get_rapidapi_client
from app.services.travel_service import TravelService

router = APIRouter(prefix="", tags=["travel"])

def get_travel_service() -> TravelService:
    return TravelService(get_rapidapi_client())

@router.get("/flights/search")
async def search_flights(
    origin: str,
    destination: str,
    date: str,
    return_date: str = None,
    service: TravelService = Depends(get_travel_service),
):
    try:
        return service.search_flights(origin, destination, date, return_date)
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

@router.get("/hotels/by-city")
async def get_hotels_by_city(
    city_code: str,
    pet_friendly: bool = False,
    service: TravelService = Depends(get_travel_service),
):
    try:
        return service.get_hotels_by_city(city_code, pet_friendly)
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

@router.get("/activities")
async def get_tours_and_activities(
    lat: float,
    lon: float,
    radius: int = 1,
    service: TravelService = Depends(get_travel_service),
):
    try:
        return service.get_activities(lat, lon, radius)
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

@router.get("/activities/by-city")
async def get_activities_by_city(
    city_code: str,
    radius: int = 1,
    service: TravelService = Depends(get_travel_service),
):
    try:
        return service.get_activities_by_city(city_code, radius)
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

@router.get("/hotels/offers")
async def get_hotel_offers(
    hotel_ids: list[str] = Query(..., alias="hotelIds"),
    check_in_date: str = Query(..., alias="checkInDate"),
    adults: int = 1,
    service: TravelService = Depends(get_travel_service),
):
    try:
        return service.get_hotel_offers(hotel_ids, check_in_date, adults)
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error)) from error