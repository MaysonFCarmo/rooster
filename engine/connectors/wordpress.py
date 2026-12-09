
import requests

from html import unescape

from engine.config import WORDPRESS_URL, REQUEST_TIMEOUT
from engine.models.content import SourceContent


class WordPressConnector:

    def __init__(self, base_url=WORDPRESS_URL):
        self.base_url = base_url.rstrip("/")
        self.api_url = f"{self.base_url}/wp-json/wp/v2"

    def get_posts(self) -> list[SourceContent]:

        posts = []
        page = 1

        while True:

            response = requests.get(
                f"{self.api_url}/posts",
                params={
                    "page": page,
                    "per_page": 100,
                    "_fields": "id,type,title,slug,content,status,link"
                },
                timeout=REQUEST_TIMEOUT
            )

            response.raise_for_status()

            data = response.json()

            for item in data:

                content = SourceContent(
                    source_id=item["id"],
                    source_type=item["type"],
                    title=unescape(item["title"]["rendered"]),
                    slug=item["slug"],
                    content_html=item["content"]["rendered"],
                    status=item["status"],
                    source_url=item["link"]
                )

                posts.append(content)

            total_pages = int(
                response.headers["X-WP-TotalPages"]
            )

            if page >= total_pages:
                break

            page += 1

        return posts
