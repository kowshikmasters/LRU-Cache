from lru_cache import LRU_Cache


def main() -> None:
    cache = LRU_Cache(2)
    cache.put("a", 1)
    cache.put("b", 2)

    print("get(a):", cache.get("a"))  # 1

    cache.put("c", 3)  # evicts "b"
    print("get(b):", cache.get("b"))  # None

    cache.put("d", 4)  # evicts "a"
    print("get(a):", cache.get("a"))  # None
    print("get(c):", cache.get("c"))  # 3
    print("get(d):", cache.get("d"))  # 4


if __name__ == "__main__":
    main()
