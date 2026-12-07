"""Sample news data.

Phase 1 keeps the articles in code so the deployment has no database to worry about.
Later you can replace ARTICLES with a PostgreSQL (Amazon RDS) query.
"""

ARTICLES = [
    {
        "id": 1,
        "title": "City opens free Wi-Fi in 20 public parks",
        "category": "Local",
        "summary": "The municipal corporation has switched on free Wi-Fi in 20 parks, with more locations planned next quarter.",
        "source": "City Desk",
        "published_at": "2026-12-01T09:30:00Z",
    },
    {
        "id": 2,
        "title": "Startup unveils low-cost solar pump for small farms",
        "category": "Technology",
        "summary": "A young engineering team has built a solar-powered water pump aimed at farmers with less than two acres of land.",
        "source": "Tech Desk",
        "published_at": "2026-12-01T11:15:00Z",
    },
    {
        "id": 3,
        "title": "District cricket final goes to a last-over finish",
        "category": "Sports",
        "summary": "The district final was decided off the very last ball in front of a packed stadium.",
        "source": "Sports Desk",
        "published_at": "2026-12-02T06:45:00Z",
    },
    {
        "id": 4,
        "title": "Local markets see festive season boost in sales",
        "category": "Business",
        "summary": "Traders report a double-digit rise in footfall and sales compared with the same period last year.",
        "source": "Business Desk",
        "published_at": "2026-12-02T08:00:00Z",
    },
    {
        "id": 5,
        "title": "Road widening work begins on the main highway stretch",
        "category": "Local",
        "summary": "Traffic diversions are in place for the next six weeks while the road is widened.",
        "source": "City Desk",
        "published_at": "2026-12-02T10:20:00Z",
    },
    {
        "id": 6,
        "title": "Schools introduce coding clubs for upper primary classes",
        "category": "Education",
        "summary": "A new after-school programme will teach basic programming to students in classes 6 to 8.",
        "source": "Education Desk",
        "published_at": "2026-12-03T07:10:00Z",
    },
]

CATEGORIES = sorted({a["category"] for a in ARTICLES})
