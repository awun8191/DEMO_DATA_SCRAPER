import sys
from pathlib import Path
from typing import List
from fastapi import APIRouter, Depends, Query

# Ensure package directory is on sys.path when executed directly
current_dir = Path(__file__).resolve().parent
parent_dir = current_dir.parent
if str(parent_dir) not in sys.path:
    sys.path.insert(0, str(parent_dir))

try:
    from data_model.output_body import DataOutput
    from service.jumia_scrapper import DataExtractorService, get_data_extractor_service
except ImportError:
    from src.data_model.output_body import DataOutput
    from src.service.jumia_scrapper import DataExtractorService, get_data_extractor_service

scrap_router = APIRouter(prefix="/scrap", tags=["Scrapper"])


@scrap_router.get("/", response_model=List[DataOutput])
def search_items(
    q: str = Query(..., min_length=1, description="Search term for products (e.g. shoe, shirt, bag)"),
    data_extractor: DataExtractorService = Depends(get_data_extractor_service),
) -> List[DataOutput]:
    """Search and scrape product demo data by query keyword."""
    return data_extractor.search(q)
