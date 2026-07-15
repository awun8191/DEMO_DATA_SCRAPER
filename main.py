from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from route.scrape import scrap_router

router = FastAPI()

router.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

router.include_router(scrap_router)