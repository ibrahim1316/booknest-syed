import time

class TTLCache:

    def __init__(self):
        self._cache = {}
        self.hits = 0
        self.misses = 0

    def set(self, key, value, ttl):
        if ttl <= 0:
            raise ValueError("TTL must be greater than zero")
        
        expiry = time.monotonic() + ttl

        self._cache[key] = {
            "value": value,
            "expiry": expiry
        }

    def get(self, key):
        item = self._cache.get(key)

        if item is None:
            self.misses += 1
            return None

        if time.monotonic() >= item["expiry"]:
            del self._cache[key]
            self.misses += 1
            return None

        self.hits += 1
        return item["value"]

    def delete(self, key):
        self._cache.pop(key, None)

    def clear(self):
        self._cache.clear()
        self.hits = 0
        self.misses = 0

catalog_cache = TTLCache()


