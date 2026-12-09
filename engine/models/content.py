
from pydantic import BaseModel


class SourceContent(BaseModel):
    source_id: int
    source_type: str
    title: str
    slug: str
    content_html: str
    status: str
    source_url: str
