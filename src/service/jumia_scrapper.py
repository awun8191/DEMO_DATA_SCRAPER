import sys
from pathlib import Path
from typing import List, Optional

# Ensure package directory is on sys.path when executed directly
current_dir = Path(__file__).resolve().parent
parent_dir = current_dir.parent
if str(parent_dir) not in sys.path:
    sys.path.insert(0, str(parent_dir))

try:
    from data_model.output_body import DataOutput
    from repository.abstract_data_extractor import AbstractDataExtractor
    from repository.repository_jumia_data_extractor import RepositoryDataExtraction
except ImportError:
    from src.data_model.output_body import DataOutput
    from src.repository.abstract_data_extractor import AbstractDataExtractor
    from src.repository.repository_jumia_data_extractor import RepositoryDataExtraction


class DataExtractorService:

    def __init__(self, extractor: Optional[AbstractDataExtractor] = None):
        self.extractor = extractor if extractor is not None else RepositoryDataExtraction()

    def search(self, q: str) -> List[DataOutput]:
        try:
            res = self.extractor.search(q)
            return res if res is not None else []
        except Exception as e:
            print(f"[ERROR] Service search failed: {e}")
            return []


def get_data_extractor_service() -> DataExtractorService:
    """Dependency provider for FastAPI route handlers."""
    return DataExtractorService()


if __name__ == "__main__":
    service = DataExtractorService()
    result = service.search("shirt")
    print(f"Service returned {len(result)} items:")
    for item in result[:3]:
        print(f"- {item.title}: {item.image_url}")
