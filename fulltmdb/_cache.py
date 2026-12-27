"""Bounded in-memory storage, private to a single client."""

from collections import OrderedDict
from collections.abc import Hashable
from copy import deepcopy
from threading import Lock
from time import monotonic
from typing import Any


class ReadCache:
    def __init__(self, ttl: float, capacity: int):
        self._ttl = ttl
        self._capacity = capacity
        self._items: OrderedDict[Hashable, tuple[float, Any]] = OrderedDict()
        self._lock = Lock()

    def get(self, key: Hashable) -> Any | None:
        with self._lock:
            entry = self._items.get(key)
            if entry is None:
                return None
            if entry[0] <= monotonic():
                del self._items[key]
                return None
            self._items.move_to_end(key)
            return deepcopy(entry[1])

    def put(self, key: Hashable, value: Any) -> None:
        with self._lock:
            self._items[key] = (monotonic() + self._ttl, deepcopy(value))
            self._items.move_to_end(key)
            if len(self._items) > self._capacity:
                self._items.popitem(last=False)

    def purge(self) -> None:
        with self._lock:
            now = monotonic()
            for key in list(self._items):
                if self._items[key][0] <= now:
                    del self._items[key]

    def clear(self) -> None:
        with self._lock:
            self._items.clear()
