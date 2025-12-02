"""
Design and implement an LRU (Least Recently Used) Cache. Your cache should support the following operations in O(1) time complexity:
get(key): Return the value (will always be positive) of the key if the key exists in the cache, otherwise return -1.

put(key, value): Update the value of the key if it exists. Otherwise, add the key-value pair to the cache. If the number of keys exceeds the capacity from this operation, evict the least recently used key.
Constraints:

The cache must have a fixed capacity provided at initialization.

All operations must run in constant time — O(1).
Farrukh Shahid
5:56 PM
Description: LRU (Least Recently Used) Cache is a data structure that stores a limited number of items and automatically evicts the least recently used item when it reaches its capacity.
capacity: 4
"""
from collections import OrderedDict


class LurCache:
    def __init__(self, capacity):
        self.caches = OrderedDict()
        self.capacity = capacity

    def get(self, key):
        """
        return the value of the key if the key exists in the cache, otherwise return -1.
        """
        if key in self.caches:
            value = self.caches[key]
            print(f"getting item from the cache {key} and value is {value}")
            self.caches.move_to_end(key)
            return value
        return -1

    def evict_lru(self):
        """
        evict the least recently used item from the cache.
        """
        if self.caches:
            self.caches.popitem(last=False)

    def put(self, key, value):
        if key in self.caches:
            print(f"updating existing item in cache {key}:{value}")
            self.caches[key] = value
            self.caches.move_to_end(key)
        elif len(self.caches) < self.capacity:
            print(f"adding new item to the cache {key}:{value}")
            self.caches[key] = value
        else:
            print("cache is full, evicting least recently used item")
            self.evict_lru()
            self.caches[key] = value



if __name__ == '__main__':
    cache = LurCache(4)
    cache.put(1, 10)
    cache.put(2, 20)
    cache.put(3, 30)
    print(cache.get(1))  # Should return 10
    cache.put(4, 40)
    print(cache.get(2))  # Should return 20
    cache.put(5, 50)     # This should evict key 3
    print(cache.get(3))  # Should return -1 (not found)
    print(cache.get(4))  # Should return 40
    print(cache.get(5))  # Should return 50
    print(cache.put(6, 60))  # This should evict key 1
    print(cache.get(1))  # Should return -1 (not found)
