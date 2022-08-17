from pathlib import Path

from patternbox.storage import PatternStore, Pattern


def test_store_roundtrip_tmp_path(tmp_path: Path) -> None:
    db_path = tmp_path / "patterns.json"
    store = PatternStore(path=db_path)
    patterns = [
        Pattern(title="hello", body="world", tags=["misc"]),
        Pattern(title="grep", body="grep -R pattern .", tags=["shell"]),
    ]

    store.save(patterns)
    loaded = store.load()

    assert [p.title for p in loaded] == ["hello", "grep"]

