from fastapi import APIRouter, Depends
from service.jumia_scrapper import DataExtractorService

scrap_router = APIRouter(prefix="/scrap", tags=["Scrapper"])


@scrap_router.get("/")
def search_items(q: str, data_extractor: DataExtractorService = Depends()):
    return data_extractor.search(q)
