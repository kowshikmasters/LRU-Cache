import threading
from typing import TypeVar, Generic, Optional, Dict
from double_linked_list import Doubly_Linked_List
from node import Node

K = TypeVar('K')
V = TypeVar('V')

class LRU_Cache(Generic[K, V]):
    def __init__(self, capacity: int):
        self.size = capacity
        self.nodes_list: Doubly_Linked_List[K, V] = Doubly_Linked_List()
        self.hash_map: Dict[K, Node[K, V]] = {}
        self.lock = threading.Lock()
    
    def get(self, key: K) -> Optional[V]:
        with self.lock:
            if key not in self.hash_map:
                return None
            self.nodes_list.move_to_start(self.hash_map[key])
            return self.hash_map[key].value
    
    def put(self, key: K, value: V):
        with self.lock:
            if key in self.hash_map:
                node = self.hash_map[key]
                node.value = value
                self.nodes_list.move_to_start(node)
            
            else:
                if len(self.hash_map) >= self.size:
                    last_node = self.nodes_list.remove_last()
                    if last_node:
                        del self.hash_map[last_node.key]

                node = Node(key, value)
                self.nodes_list.add_first(node)
                self.hash_map[key] = node