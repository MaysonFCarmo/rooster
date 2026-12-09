
from unittest.mock import Mock

import requests
import pytest

from engine.connectors.wordpress import WordPressConnector


def test_get_posts(monkeypatch):

    response = Mock()

    response.headers = {
        "X-WP-TotalPages": "1"
    }

    response.json.return_value = [
        {
            "id": 6,
            "type": "post",
            "title": {
                "rendered": "Tecnologia &amp; Inovação"
            },
            "slug": "tecnologia-inovacao",
            "content": {
                "rendered": "<p>Conteúdo de teste</p>"
            },
            "status": "publish",
            "link": "http://localhost:8081/tecnologia-inovacao/"
        }
    ]

    monkeypatch.setattr(
        requests,
        "get",
        Mock(return_value=response)
    )

    connector = WordPressConnector()
    posts = connector.get_posts()

    assert len(posts) == 1
    assert posts[0].source_id == 6
    assert posts[0].source_type == "post"
    assert posts[0].title == "Tecnologia & Inovação"
    assert posts[0].slug == "tecnologia-inovacao"
    assert posts[0].content_html == "<p>Conteúdo de teste</p>"
    assert posts[0].status == "publish"


def test_empty_posts(monkeypatch):

    response = Mock()

    response.headers = {
        "X-WP-TotalPages": "0"
    }

    response.json.return_value = []

    monkeypatch.setattr(
        requests,
        "get",
        Mock(return_value=response)
    )

    connector = WordPressConnector()

    assert connector.get_posts() == []


def test_connection_error(monkeypatch):

    monkeypatch.setattr(
        requests,
        "get",
        Mock(
            side_effect=requests.ConnectionError(
                "WordPress indisponível"
            )
        )
    )

    connector = WordPressConnector()

    with pytest.raises(requests.ConnectionError):
        connector.get_posts()
