import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import uvicorn

# Ensure src directory is in sys.path
src_dir = Path(__file__).resolve().parent / "src"
if str(src_dir) not in sys.path:
    sys.path.insert(0, str(src_dir))

try:
    from route.scrape import scrap_router
except ImportError:
    from src.route.scrape import scrap_router

app = FastAPI(
    title="Demo Data Scraper API",
    description="A demonstration API for scraping and extracting product demo data.",
    version="0.1.0",
)

# Alias for backwards compatibility
router = app

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(scrap_router)


@app.get("/", include_in_schema=False)
def serve_ui():
    """Serve the demo web UI at the root path."""
    index_file = Path(__file__).resolve().parent / "index.html"
    if index_file.exists():
        return FileResponse(index_file)
    return {"message": "Demo Data Scraper API is active. Visit /docs for OpenAPI docs."}


if __name__ == "__main__":
    print("Starting Demo Data Scraper server on http://localhost:8000 ...")
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)