"""Scan SFX source folders -> catalog.json (+ optional copy/hardlink into ./sfx/<category>/).

Usage:
  python scripts/build_catalog.py                 # catalog only, sources = defaults below
  python scripts/build_catalog.py --copy          # also hardlink/copy audio into ./sfx/<category>/
  python scripts/build_catalog.py --probe         # also record duration_sec via ffprobe (slow)
  python scripts/build_catalog.py --source "D:\\\\SFX extra:CC0"   # add a source (repeatable)

Defaults (edit SOURCES): Desktop\\SFX (private only - check pack licenses) and the
stickman b-audio-library (Kenney/RubberDuck/etc. - verify per-folder license before publishing).
GitHub limits: file <100MB, keep repo ideally <1GB. Duplicates (same sha256) are skipped.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sfx_core import AUDIO_EXTS, ROOT, slugify  # noqa: E402

USER = Path.home()
SOURCES = [
    # (path, source_name, license_note)
    (USER / "Desktop" / "SFX", "desktop-sfx", "unknown - commercial packs (UR.FASTEDITOR); keep repo PRIVATE, verify before any public use"),
    (USER / "stickman-video-director" / "skills" / "directing-stickman-videos" / "assets" / "b-audio-library" / "audio",
     "b-audio-library", "mixed CC0 (Kenney/RubberDuck) + freesound - verify per legacy folder before publishing"),
    (ROOT / "imports" / "lotsofsounds-cc0", "lotsofsounds-cc0",
     "CC0 per Lots of Sounds free sample API README - verify per-sound terms before public redistribution (see imports/lotsofsounds-cc0/provenance.json)"),
]

# keyword -> category (first hit wins after the generic checks in categorize())
KEYWORDS: dict[str, list[str]] = {
    "transition": ["whoosh", "swoosh", "swish", "transition", "wipe", "riser", "sweep"],
    "camera": ["camera", "shutter"],
    "ui-click": ["click", "tap", "ding", "bell", "pop", "button", "interface", "zap", "electric"],
    "impact": ["hit", "impact", "thud", "thump", "boom", "crash", "slam", "punch", "metal_hit", "wood_hit", "drum", "explosion", "gong", "cannon", "heartbeat", "heart beat"],
    "cartoon": ["boing", "bounce", "squeak", "slide-whistle", "whistle", "boing", "spring", "cartoon"],
    "nature-loop": ["rain", "water", "loop", "ambient", "amb", "birds", "crickets", "wind", "fire", "ocean", "waves", "sea", "river", "stream", "waterfall", "beach", "tide", "surf", "drone", "pad", "atmosphere", "ambience"],
    "animals": ["dog", "cat", "horse", "gallop", "trot"],
    "crowd-voice": ["applause", "crowd", "laughter", "laugh", "rimshot", "evil-laugh", "chant", "choir", "whisper"],
    "vehicle": ["car", "engine", "horn", "door"],
    "glass-break": ["glass", "break", "scratch", "record"],
}
ALL_KEYWORDS = [(cat, kws) for cat, kws in KEYWORDS.items()]


def categorize(name: str, folder: str) -> tuple[str, list[str]]:
    hay = f"{folder} {name}".lower()
    tags = set()
    for cat, kws in ALL_KEYWORDS:
        for kw in kws:
            if kw in hay:
                tags.add(kw.replace(" ", "-"))
                return cat, sorted(tags | {cat})
    return "misc", sorted(tags)


def sha256_of(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def probe_duration(p: Path) -> float | None:
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
            capture_output=True, text=True, timeout=20,
        )
        return round(float(out.stdout.strip()), 3) if out.returncode == 0 and out.stdout.strip() else None
    except Exception:
        return None


def place(src: Path, dest: Path) -> None:
    """Hardlink if possible (same volume, no extra disk), else copy."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        return
    try:
        os.link(src, dest)
    except OSError:
        import shutil

        shutil.copyfile(src, dest)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--copy", action="store_true", help="hardlink/copy audio into ./sfx/<category>/ for the git repo")
    ap.add_argument("--probe", action="store_true", help="record duration via ffprobe (slow)")
    ap.add_argument("--source", action="append", default=[], help="'path:license_note' extra source (repeatable)")
    ap.add_argument("--output", default=str(ROOT / "catalog.json"))
    args = ap.parse_args()

    sources = list(SOURCES)
    for s in args.source:
        path, _, note = s.partition(":")
        sources.append((Path(path), Path(path).name, note or "unknown"))

    # provenance tags for the lotsofsounds import (fs-id -> tags), so e.g. "chant" finds files whose names lack the word
    prov_tags: dict[str, list[str]] = {}
    prov_path = ROOT / "imports" / "lotsofsounds-cc0" / "provenance.json"
    if prov_path.exists():
        for m in json.loads(prov_path.read_text(encoding="utf-8")):
            prov_tags[m["id"]] = [str(t).lower() for t in m.get("tags", [])]

    # excluded shas (large/low-value trims) - see scripts/excluded-sha256.txt
    excluded_sha: set[str] = set()
    excl_path = Path(__file__).resolve().parent / "excluded-sha256.txt"
    if excl_path.exists():
        for line in excl_path.read_text(encoding="utf-8").splitlines():
            tok = line.split()[0].lower() if line.split() else ""
            if tok and not line.lstrip().startswith("#") and len(tok) == 64:
                excluded_sha.add(tok)

    seen_sha: set[str] = set()
    seen_id: set[str] = set()
    entries, skipped_dup, skipped_big, skipped_excl, total_bytes = [], 0, 0, 0, 0
    for root, source_name, license_note in sources:
        if not root.exists():
            print(f"SKIP missing source: {root}")
            continue
        for p in sorted(root.rglob("*")):
            if not p.is_file() or p.suffix.lower() not in AUDIO_EXTS:
                continue
            size = p.stat().st_size
            if size > 100 * 1024 * 1024:
                skipped_big += 1
                print(f"SKIP >100MB (GitHub limit): {p}")
                continue
            digest = sha256_of(p)
            if digest in excluded_sha:
                skipped_excl += 1
                continue
            if digest in seen_sha:
                skipped_dup += 1
                continue
            seen_sha.add(digest)
            folder = p.parent.name
            category, tags = categorize(p.name, folder)
            if source_name == "lotsofsounds-cc0":
                fs_id = p.stem.split(" - ")[0].strip().lower()
                tags = sorted(set(tags) | set(prov_tags.get(fs_id, [])))
            sid = slugify("--".join([source_name, str(p.relative_to(root).parent), p.stem]))
            base, n = sid, 2
            while sid in seen_id:
                sid = f"{base}-{n}"
                n += 1
            seen_id.add(sid)
            if source_name == "lotsofsounds-cc0":
                # single canonical copy lives in imports/ (avoid duplicating into sfx/)
                repo_path = f"imports/lotsofsounds-cc0/{p.name}"
            else:
                repo_path = f"sfx/{category}/{sid}{p.suffix.lower()}"
                if args.copy:
                    place(p, ROOT / repo_path)
            entry = {
                "id": sid,
                "filename": p.name,
                "repo_path": repo_path,
                "ext": p.suffix.lower(),
                "size_bytes": size,
                "sha256": digest,
                "source": source_name,
                "category": category,
                "tags": tags,
                "license_note": license_note,
            }
            if args.probe:
                entry["duration_sec"] = probe_duration(p)
            entries.append(entry)
            total_bytes += size

    # prune orphan audio under sfx/ (leftovers from recategorization / exclusions)
    keep_paths = {e["repo_path"] for e in entries}
    pruned = pruned_bytes = 0
    sfx_root = ROOT / "sfx"
    if sfx_root.exists():
        for p in sorted(sfx_root.rglob("*")):
            if p.is_file() and p.suffix.lower() in AUDIO_EXTS and str(p.relative_to(ROOT)).replace("\\", "/") not in keep_paths:
                pruned_bytes += p.stat().st_size
                p.unlink()
                pruned += 1

    out = Path(args.output)
    out.write_text(json.dumps({"version": 1, "count": len(entries), "sfx": entries}, indent=1), encoding="utf-8")
    print(f"Wrote {out}  entries={len(entries)}  unique_MB={total_bytes/1e6:.1f}  dup_skipped={skipped_dup}  >100MB_skipped={skipped_big}  excluded={skipped_excl}  pruned_orphans={pruned} ({pruned_bytes/1e6:.1f}MB)")
    cats: dict[str, int] = {}
    for e in entries:
        cats[e["category"]] = cats.get(e["category"], 0) + 1
    print("Categories:", cats)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
