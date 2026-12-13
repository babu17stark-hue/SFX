"""MCP server: SFX tools for OpenCode / Claude / any MCP client.

Run (stdio):  python mcp_server.py
Env: SFX_CATALOG, SFX_CACHE_DIR, SFX_SOURCE_ROOTS, SFX_GITHUB_OWNER,
     SFX_GITHUB_REPO, SFX_GITHUB_BRANCH, SFX_GITHUB_TOKEN (or GITHUB_TOKEN)
"""
from mcp.server.fastmcp import FastMCP

import sfx_core

mcp = FastMCP("sfx")
_catalog: list[dict] | None = None


def _cat() -> list[dict]:
    global _catalog
    if _catalog is None:
        _catalog = sfx_core.load_catalog()
    return _catalog


def _public(e: dict) -> dict:
    return {k: e.get(k) for k in ("id", "filename", "category", "tags", "ext", "size_bytes", "repo_path", "license_note")}


@mcp.tool()
def search_sfx(query: str = "", category: str = "", limit: int = 10) -> list[dict]:
    """Search the SFX library by keyword (e.g. 'whoosh', 'camera click', 'rain loop').
    Returns matches with id, filename, category, tags. Use the id with download_sfx."""
    return [_public(e) for e in sfx_core.search(_cat(), query, category, limit)]


@mcp.tool()
def list_categories() -> dict[str, int]:
    """List SFX categories and how many files each has."""
    return sfx_core.categories(_cat())


@mcp.tool()
def get_sfx_info(sfx_id: str) -> dict:
    """Metadata for one SFX by id or filename."""
    return _public(sfx_core.find(_cat(), sfx_id))


@mcp.tool()
def download_sfx(sfx_id: str, dest_dir: str = "") -> dict:
    """Download/copy one SFX (by id or filename) to dest_dir (default: ~/.cache/sfx-mcp).
    Returns the local_path to use in ffmpeg/editing. Pulls from the GitHub repo if not local."""
    return sfx_core.get_sfx(_cat(), sfx_id, dest_dir or None)


if __name__ == "__main__":
    mcp.run()
