from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_list_news():
    r = client.get("/api/news")
    assert r.status_code == 200
    assert r.json()["count"] > 0


def test_filter_by_category():
    r = client.get("/api/news", params={"category": "sports"})
    assert r.status_code == 200
    assert all(a["category"] == "Sports" for a in r.json()["items"])


def test_get_one_article():
    r = client.get("/api/news/1")
    assert r.status_code == 200
    assert r.json()["id"] == 1


def test_missing_article_returns_404():
    assert client.get("/api/news/9999").status_code == 404


def test_home_page_renders():
    r = client.get("/")
    assert r.status_code == 200
    assert "News Channel" in r.text
