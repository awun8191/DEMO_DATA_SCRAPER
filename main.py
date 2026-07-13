from fastapi import FastAPI
from route.scrape import scrap_router

router = FastAPI()

router.include_router(scrap_router)