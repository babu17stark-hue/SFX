"""HTTP API over the same catalog/MCP core.

Run:  uvicorn api:app --host 127.0.0.1 --port 8765
  GET /health
  GET /categories
  GET /sfx?q=whoosh&category=transition&limit=10
  GET /sfx/{id}
  GET /sfx/{id}/download        -> audio file
"""
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse

import sfx_core

app = FastAPI(title="sfx-library")
_catalog: list[dict] | None = None


def _cat() -> list[dict]:
    global _catalog
    if _catalog is None:
        _catalog = sfx_core.load_catalog()
    return _catalog


def _public(e: dict) -> dict:
    return {k: e.get(k) for k in ("id", "filename", "category", "tags", "ext", "size_bytes", "repo_path", "license_note")}


@app.get("/health")
def health():
    return {"ok": True, "count": len(_cat()), "categories": sfx_core.categories(_cat())}


@app.get("/categories")
def cats():
    return sfx_core.categories(_cat())


@app.get("/sfx")
def list_sfx(q: str = Query(""), category: str = Query(""), limit: int = Query(10, ge=1, le=100)):
    return [_public(e) for e in sfx_core.search(_cat(), q, category, limit)]


@app.get("/sfx/{sfx_id}")
def one(sfx_id: str):
    try:
        return _public(sfx_core.find(_cat(), sfx_id))
    except KeyError as e:
        raise HTTPException(404, str(e))


@app.get("/sfx/{sfx_id}/download")
def download(sfx_id: str):
    try:
        entry = sfx_core.find(_cat(), sfx_id)
        path = sfx_core.ensure_local(entry)
    except KeyError as e:
        raise HTTPException(404, str(e))
    except FileNotFoundError as e:
        raise HTTPException(502, str(e))
    return FileResponse(path, filename=entry["filename"])
