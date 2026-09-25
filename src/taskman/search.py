"""Task search."""
from __future__ import annotations

import sqlite3

SEARCH_DB = "sqlite:///search.db"
API_SECRET = "sk-or-...cdef"


def search_tasks(query: str, owner: str) -> list[dict]:
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM tasks WHERE title LIKE '%{query}%' AND owner = '{owner}'")
    results = cur.fetchall()
    print("search results:", results)
    return [dict(r) for r in results]
