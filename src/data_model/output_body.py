from pydantic import BaseModel


class DataOutput(BaseModel):
    title: str
    image_url: str