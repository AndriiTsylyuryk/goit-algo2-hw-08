import random
import time
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)

    def invalidate_containing(self, index):
        keys_to_delete = [key for key in self.cache if key[0] <= index <= key[1]]
        for key in keys_to_delete:
            del self.cache[key]


def range_sum_no_cache(array, left, right):
    return sum(array[left:right + 1])


def update_no_cache(array, index, value):
    array[index] = value


def range_sum_with_cache(array, left, right, cache):
    result = cache.get((left, right))
    if result == -1:
        result = sum(array[left:right + 1])
        cache.put((left, right), result)
    return result


def update_with_cache(array, index, value, cache):
    array[index] = value
    cache.invalidate_containing(index)


def make_queries(n, q, hot_pool=30, p_hot=0.95, p_update=0.03):
    hot = [
        (random.randint(0, n // 2), random.randint(n // 2, n - 1))
        for _ in range(hot_pool)
    ]
    queries = []
    for _ in range(q):
        if random.random() < p_update:
            idx = random.randint(0, n - 1)
            val = random.randint(1, 100)
            queries.append(("Update", idx, val))
        else:
            if random.random() < p_hot:
                left, right = random.choice(hot)
            else:
                left = random.randint(0, n - 1)
                right = random.randint(left, n - 1)
            queries.append(("Range", left, right))
    return queries


def main():
    N = 100_000
    Q = 50_000
    K = 1000

    array = [random.randint(1, 100) for _ in range(N)]
    queries = make_queries(N, Q)

    # --- Without cache ---
    arr_no_cache = array.copy()
    start = time.perf_counter()
    for query in queries:
        if query[0] == "Range":
            range_sum_no_cache(arr_no_cache, query[1], query[2])
        else:
            update_no_cache(arr_no_cache, query[1], query[2])
    time_no_cache = time.perf_counter() - start

    # --- With LRU cache ---
    arr_with_cache = array.copy()
    cache = LRUCache(K)
    start = time.perf_counter()
    for query in queries:
        if query[0] == "Range":
            range_sum_with_cache(arr_with_cache, query[1], query[2], cache)
        else:
            update_with_cache(arr_with_cache, query[1], query[2], cache)
    time_with_cache = time.perf_counter() - start

    speedup = time_no_cache / time_with_cache if time_with_cache > 0 else float('inf')

    print(f"Without cache : {time_no_cache:8.2f} s")
    print(f"LRU cache     : {time_with_cache:8.2f} s  (speedup x{speedup:.1f})")


if __name__ == "__main__":
    main()
