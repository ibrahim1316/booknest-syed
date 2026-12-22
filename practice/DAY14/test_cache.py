import pytest

from app.core.cache import TTLCache

def test_set_and_get():
    cache = TTLCache()

    cache.set("book","Python",ttl=60)

    assert cache.get("book") == "Python"

def test_get_missing_key():
    cache = TTLCache()

    assert cache.get("unknown") is None
    assert cache.misses == 1

def test_expired_entry(monkeypatch):
    cache = TTLCache()

    current_time = 100.0

    monkeypatch.setattr(
        "app.core.cache.time.monotonic",
        lambda: current_time
    )

    cache.set("book","Python",ttl=5)

    current_time = 106.0

    assert cache.get("book") is None
    assert cache.misses == 1


def test_delete():
    cache = TTLCache()

    cache.set("book","Python",ttl=60)
    cache.delete("book")

    assert cache.get("book") is None

def test_clear():
    cache = TTLCache()

    cache.set("book", "Python", ttl=60)
    cache.set("user", "Ibrahim", ttl=60)

    cache.clear()

    assert cache.get("book") is None
    assert cache.get("user") is None


def test_hit_and_miss_counters():
    cache = TTLCache()

    cache.set("book", "Python", ttl=60)

    cache.get("book")
    cache.get("unknown")

    assert cache.hits == 1
    assert cache.misses == 1

def test_invalid_ttl():
    cache = TTLCache()

    with pytest.raises(ValueError):
        cache.set("book","Python",ttl=0)

def test_delete_nonexistent_key():
    cache = TTLCache()

    cache.delete("unknown")

    assert cache.hits == 0
    assert cache.misses == 0


