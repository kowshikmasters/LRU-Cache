from typing import TypeVar, Generic, Optional
from node import Node

K = TypeVar('K')
V = TypeVar('V')

class Doubly_Linked_List(Generic[K, V]):
    def __init__(self):
        self.head: Node[K, V] = Node(None, None)
        self.tail: Node[K, V] = Node(None, None)
        self.head.next = self.tail
        self.tail.prev = self.head
        self._size = 0

    def add_first(self, node: Node[K, V]):
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
        node.prev = self.head
        self._size += 1

    def remove_last(self) -> Optional[Node[K, V]]:
        if self.head.next != self.tail:
            last_node = self.tail.prev
            self.remove(last_node)
            return last_node
        else:
            return None
        
    def move_to_start(self, node: Node[K, V]):
        self.remove(node)
        self.add_first(node)
    
    def remove(self, node: Node[K, V]):
        node.prev.next = node.next
        node.next.prev = node.prev
        node.next = None
        node.prev = None
        self._size -= 1

    def __len__(self) -> int:
        return self._size
