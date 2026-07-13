from typing import List

from data_model.output_body import DataOutput
from repository.abstract_data_extractor import AbstractDataExtractor
import requests
from bs4 import BeautifulSoup


class RepositoryDataExtraction(AbstractDataExtractor):

    def __init__(self):
        self.search_url = "https://www.jumia.com.ng/catalog/?q="

    def _fetch_page(self, url: str) -> BeautifulSoup:
        res = requests.get(url)
        try:
            if res:
                soup = BeautifulSoup(res.text, "html.parser")
                return soup
            else:
                raise ValueError("Couldn't prepare soup")
        except Exception as e:
            print(f"ERROR: {e}")
            raise e

    def _normalize_query(self, q: str) -> str | None:
        if q:
            return q.replace(" ", "+")
        return None

    def _search_for_item_page(self, q):
        search_value = self._normalize_query(q)

        try:
            if search_value:
                page = self._fetch_page(f"{self.search_url}{search_value}")
                return page
            return ValueError("Page Not Found")
        except Exception as e:
            print(f"ERROR: {e}")
            raise e

    def _extract_data_from_page(self, page) -> List:
        p: BeautifulSoup = page
        items = []

        try:
            if p:
                print(f"Got Page: {p.text[:20]}")
                results = p.select("article.prd.c-prd.col > a.core")
                for i in results:
                    items.append(
                        DataOutput(
                            title=i.select("div.info > h3")[0].text,
                            image_url=i.select("div.img-c > img")[0]["data-src"],
                        )
                    )
                return items
            else:
                raise ValueError("No data Found")
        except Exception as e:
            print(f"Error: {e}")
            raise e


    def search(self, q: str) -> List[DataOutput]:
        s = self._search_for_item_page(q)
        data =  self._extract_data_from_page(s)

        if data:
            return data
        else:
            raise ValueError("No Data found")








if __name__ == "__main__":
    scrap = RepositoryDataExtraction()
    res = scrap.search("shoe")

    for i in res:
        print(i.image_url)
