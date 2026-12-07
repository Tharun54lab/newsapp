"""News Channel API - a small FastAPI app for practising AWS deployment."""
import urllib.request
from html import escape
from typing import Optional

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse

from .data import ARTICLES, CATEGORIES

app = FastAPI(title="News Channel API", version="1.0.0")


def _imds(path: str) -> str:
    """Read a value from the EC2 instance metadata service (IMDSv2).

    Returns "local" when the app is not running on EC2 (for example on your laptop).
    """
    base = "http://169.254.169.254/latest"
    try:
        token_req = urllib.request.Request(
            f"{base}/api/token",
            method="PUT",
            headers={"X-aws-ec2-metadata-token-ttl-seconds": "300"},
        )
        token = urllib.request.urlopen(token_req, timeout=1).read().decode()
        req = urllib.request.Request(
            f"{base}/meta-data/{path}",
            headers={"X-aws-ec2-metadata-token": token},
        )
        return urllib.request.urlopen(req, timeout=1).read().decode()
    except Exception:
        return "local"


INSTANCE_ID = _imds("instance-id")
AVAILABILITY_ZONE = _imds("placement/availability-zone")


@app.get("/health")
def health():
    """Used by the load balancer health check and by the deployment validation script."""
    return {"status": "ok"}


@app.get("/api/info")
def info():
    """Shows which server answered - handy for proving the load balancer works."""
    return {
        "instance_id": INSTANCE_ID,
        "availability_zone": AVAILABILITY_ZONE,
        "version": app.version,
    }


@app.get("/api/categories")
def list_categories():
    return {"items": CATEGORIES}


@app.get("/api/news")
def list_news(
    category: Optional[str] = Query(default=None),
    limit: int = Query(default=20, ge=1, le=100),
):
    items = ARTICLES
    if category:
        items = [a for a in items if a["category"].lower() == category.lower()]
    items = items[:limit]
    return {"count": len(items), "items": items}


@app.get("/api/news/{article_id}")
def get_news(article_id: int):
    for article in ARTICLES:
        if article["id"] == article_id:
            return article
    raise HTTPException(status_code=404, detail="Article not found")


PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>News Channel</title>
<style>
  body { font-family: system-ui, sans-serif; max-width: 760px; margin: 0 auto; padding: 16px; background: #f6f7f9; color: #1c1e21; }
  h1 { margin-bottom: 4px; }
  .server { font-size: 13px; color: #555; margin-bottom: 20px; }
  article { background: #fff; border-radius: 10px; padding: 14px 18px; margin-bottom: 12px; box-shadow: 0 1px 3px rgba(0,0,0,.08); }
  article h2 { margin: 0 0 4px; font-size: 18px; }
  .meta { color: #666; font-size: 13px; margin: 0 0 8px; }
</style>
</head>
<body>
<h1>News Channel</h1>
<div class="server">Served by instance <b>__INSTANCE__</b> in <b>__AZ__</b></div>
__CARDS__
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse)
def home():
    cards = "".join(
        "<article>"
        f"<h2>{escape(a['title'])}</h2>"
        f"<p class='meta'>{escape(a['category'])} &middot; {escape(a['source'])} &middot; {escape(a['published_at'][:10])}</p>"
        f"<p>{escape(a['summary'])}</p>"
        "</article>"
        for a in ARTICLES
    )
    return (
        PAGE.replace("__CARDS__", cards)
        .replace("__INSTANCE__", escape(INSTANCE_ID))
        .replace("__AZ__", escape(AVAILABILITY_ZONE))
    )
