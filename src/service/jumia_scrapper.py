from typing import List
from fastapi import Depends
from data_model.output_body import DataOutput
from repository.abstract_data_extractor import AbstractDataExtractor
from repository.repository_jumia_data_extractor import RepositoryDataExtraction


class DataExtractorService:

    def __init__(self, extractor: AbstractDataExtractor = Depends(RepositoryDataExtraction)):
        self.extractor = extractor

    def search(self, q: str) -> List[DataOutput] | None:
        try:
            res = self.extractor.search(q)
            if res:
                return res
            else:
                print("No data found")
                return None
        except Exception as e:
            raise e