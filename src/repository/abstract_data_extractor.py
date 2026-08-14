from abc import ABC, abstractmethod
from typing import List, Any
try:
    from data_model.output_body import DataOutput
except ImportError:
    from src.data_model.output_body import DataOutput


class AbstractDataExtractor(ABC):

    @abstractmethod
    def _search_for_item_page(self, q: str):
        pass

    @abstractmethod
    def _extract_data_from_page(self, page: Any) -> List[DataOutput]:
        pass

    @abstractmethod
    def search(self, q: str) -> List[DataOutput]:
        pass
