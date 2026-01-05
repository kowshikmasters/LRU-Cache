# Practice LRU Cache

Small practice implementation of an LRU (Least Recently Used) cache using a hash map + doubly linked list.

## Files
- `lru_cache.py`: public `LRU_Cache` API (`get`, `put`)
- `double_linked_list.py`: internal list helpers
- `node.py`: list node
- `lru_cache_demo.py`: runnable demo

## How It Works
- The hash map gives O(1) key lookup.
- The doubly linked list keeps usage order.
- Most-recently used items are at the head; least-recently used at the tail.
- On `get`/`put`, the node is moved to the front.
- When full, the tail node is evicted.

## Usage
```python
from lru_cache import LRU_Cache

cache = LRU_Cache(2)
cache.put('a', 1)
cache.put('b', 2)

print(cache.get('a'))  # 1
cache.put('c', 3)      # evicts 'b'
print(cache.get('b'))  # None
```

## Run Demo
```bash
python practice/lru_cache_demo.py
```
