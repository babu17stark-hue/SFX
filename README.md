# sfx-mcp — SFX library as MCP + API, backed by GitHub

Your AI doesn't need to know where files live. It calls `search_sfx("whoosh")`,
then `download_sfx(id)` and gets a local path to drop into ffmpeg/editing.
Files live in a **public GitHub repo** (`sfx/<category>/<id>.<ext>` + `catalog.json`);
this code sits on top of it. One shared core (`sfx_core.py`) powers both servers.

```
Desktop\SFX + b-audio-library ──build_catalog.py --copy──▶ catalog.json + sfx/ ──git push──▶ GitHub (public)
                                                                                                   │
OpenCode/Claude ──MCP (stdio)──▶ mcp_server.py ┐                                                    │ other machines
Any app/script  ──HTTP────────▶ api.py ────────┴──▶ sfx_core.py ──search──▶ catalog.json            │
                                                     └─download─▶ local file, else GitHub raw/API ──┘
```

**MCP vs API:** MCP = tools your *agent* calls natively (best for OpenCode/Claude in your editing workflow).
API = `GET /sfx?q=...` any script/app can call. You get both; they share 100% of the logic.

## Setup (this machine, already done except push)

```powershell
cd C:\Users\SSD\sfx-mcp
pip install -r requirements.txt          # mcp, fastapi, uvicorn (already present here)
python scripts/build_catalog.py --copy   # scans sources, de-dupes by sha256, hardlinks into sfx/, writes catalog.json
python scripts/build_catalog.py --copy --probe   # optional: add durations (slow, ~1800 ffprobe runs)
```

Sources are configured at the top of `scripts/build_catalog.py`: `Desktop\SFX`
(947 files, incl. UR.FASTEDITOR packs) + `b-audio-library\audio` (Kenney/RubberDuck/etc.)
+ `imports/lotsofsounds-cc0/` (79 CC0 files imported 2026-12-14 from the Lots of
Sounds free sample API — ocean/river, war drums, chant, heartbeat, whisper, gong,
explosion, electric, ambient beds, thriller/mystery drones, cinematic trailer hits,
curiosity/tension builders; provenance + per-file tags in `imports/lotsofsounds-cc0/provenance.json`).
Add more anytime: drop files in a source folder → re-run the builder → commit.

## Download (no install, works 24/7 from GitHub)

Anyone can grab files without the owner's machine being on:
`git clone https://github.com/babu17stark-hue/SFX.git`, or Code → Download ZIP on the
repo page, or individual raw files, e.g.
`https://raw.githubusercontent.com/babu17stark-hue/SFX/main/catalog.json`.

**Pull just one file (no clone):** use the search page at
<https://babu17stark-hue.github.io/SFX/> (`site/index.html`, deployed by
`.github/workflows/pages.yml`) — search the catalog, then click **This file only**
(or copy its one-file `curl` command). Each click downloads a single file from
GitHub raw storage. (Owner: enable once under Settings → Pages → Source:
*GitHub Actions*, then run the workflow.)
To *run* the MCP/API, clone + `pip install -r requirements.txt` + configure your
client (below) — that runs on your machine, not on GitHub.

## Publish to GitHub

Repo: **https://github.com/babu17stark-hue/SFX** (public, branch `main`).
To publish updates: `git add -A; git commit -m "..."; git push` from this folder.

> ⚠️ License: the UR.FASTEDITOR / downloaded packs are **not** yours to redistribute.
> ⚠️ This repo is **public**, so treat license notes seriously: only reuse/redistribute
> packs whose license allows it (Kenney/RubberDuck/Lots-of-Sounds CC0 — see per-file
> `license_note` in `catalog.json`). GitHub limits: file ≤100 MB (builder skips bigger),
> repo ideally <1 GB (this one is ~900 MB unique — it'll push, just slowly; use Git LFS if it grows).

## Use from OpenCode (MCP)

Add to `~/.config/opencode/opencode.jsonc`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "sfx": {
      "type": "local",
      "command": ["python", "C:\\Users\\SSD\\sfx-mcp\\mcp_server.py"],
      "environment": {
        "SFX_SOURCE_ROOTS": "C:\\Users\\SSD\\Desktop\\SFX",
        "SFX_CACHE_DIR": "C:\\Users\\SSD\\.cache\\sfx-mcp"
      }
    }
  }
}
```

Tools: `search_sfx(query, category, limit)`, `list_categories()`,
`get_sfx_info(id)`, `download_sfx(id, dest_dir)` → returns `local_path`.

**Skill:** [`skills/sfx-direction/SKILL.md`](skills/sfx-direction/SKILL.md) — which SFX for which
genre/moment (cinematic void vs. comedy/meme vs. mythology/ancient earthy-mass palettes,
anachronism bans, mixing gains, and this library's gaps + substitutes). Install locally by
copying `skills/sfx-direction/` to `~/.agents/skills/sfx-direction/`.
On another machine: clone `SFX`, set env instead of source roots —
`SFX_GITHUB_OWNER=babu17stark-hue`, `SFX_GITHUB_REPO=SFX`, `SFX_GITHUB_TOKEN` (fine-grained, Contents:read).
Downloads then come from GitHub into `~/.cache/sfx-mcp` on first use.

## Use the HTTP API

```powershell
uvicorn api:app --host 127.0.0.1 --port 8765
curl "http://127.0.0.1:8765/sfx?q=whoosh&limit=5"
curl -o whoosh.mp3 "http://127.0.0.1:8765/sfx/<id>/download"
```

Endpoints: `GET /health` · `GET /categories` · `GET /sfx?q=&category=&limit=` ·
`GET /sfx/{id}` · `GET /sfx/{id}/download`. To expose beyond localhost, put it
behind a tunnel/host (Render/Fly/VPS) + add auth — don't expose the bare port publicly.

## Add new SFX later

```powershell
# 1. copy files into Desktop\SFX (or pass --source "D:\NewPack:CC0")
python scripts/build_catalog.py --copy
git add -A; git commit -m "add <pack>"; git push
# other machines: git pull — catalog + files update together, MCP picks them up on restart
```

## Verify

```powershell
pip install pytest httpx
python -m pytest tests -q
```
