import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] if Path(__file__).resolve().parents[2].name == "sfx-mcp" else Path(__file__).resolve().parent.parent))

import sfx_core  # noqa: E402


def make_catalog(tmp_path):
    files = {}
    for name, data in [("whoosh-fast.mp3", b"123"), ("camera-click.wav", b"4567"), ("rain-loop.ogg", b"89")]:
        p = tmp_path / name
        p.write_bytes(data)
        files[name] = p
    cat = [
        {"id": "x-whoosh-fast", "filename": "whoosh-fast.mp3", "repo_path": "sfx/nope/whoosh-fast.mp3",
         "ext": ".mp3", "size_bytes": 3, "sha256": "a", "source": "t", "category": "transition", "tags": ["whoosh"], "license_note": "test"},
        {"id": "x-camera-click", "filename": "camera-click.wav", "repo_path": "", "ext": ".wav",
         "size_bytes": 4, "sha256": "b", "source": "t", "category": "camera", "tags": ["click"], "license_note": "test"},
        {"id": "x-rain-loop", "filename": "rain-loop.ogg", "repo_path": "", "ext": ".ogg",
         "size_bytes": 2, "sha256": "c", "source": "t", "category": "nature-loop", "tags": ["rain"], "license_note": "test"},
    ]
    # point repo_path at the temp files so ensure_local finds them without env/network
    for e in cat:
        e["_tmp"] = str(files[e["filename"]])
    return cat, files


def test_search_and_categories(tmp_path):
    cat, _ = make_catalog(tmp_path)
    assert sfx_core.search(cat, "whoosh")[0]["id"] == "x-whoosh-fast"
    assert sfx_core.search(cat, "", "camera")[0]["id"] == "x-camera-click"
    assert sfx_core.categories(cat) == {"camera": 1, "nature-loop": 1, "transition": 1}
    assert sfx_core.find(cat, "camera-click.wav")["id"] == "x-camera-click"


def test_get_sfx_copies_from_source_root(tmp_path, monkeypatch):
    cat, files = make_catalog(tmp_path)
    monkeypatch.setenv("SFX_SOURCE_ROOTS", str(tmp_path))
    dest = tmp_path / "out"
    got = sfx_core.get_sfx(cat, "x-whoosh-fast", dest)
    assert Path(got["local_path"]).read_bytes() == b"123"
