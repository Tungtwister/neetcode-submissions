class Node:
    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self.next, self.prev = None, None

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.map = {}
        self.head, self.tail = Node(-1, -1), Node(-1, -1)
        self.head.next, self.tail.prev = self.tail, self.head
        
    def add(self, node):
        end_node = self.tail.prev
        end_node.next = node
        node.next = self.tail
        self.tail.prev = node
        node.prev = end_node
    
    def remove(self, node):
        prev, next = node.prev, node.next
        prev.next = next
        next.prev = prev

    def get(self, key: int) -> int:
        if key in self.map:
            node = self.map[key]
            self.remove(node)
            self.add(node)
            return node.value  
        
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            self.remove(self.map[key])
        self.map[key] = Node(key, value)
        self.add(self.map[key])
        
        if len(self.map) > self.capacity:
            remove_node = self.head.next
            self.remove(remove_node)
            del self.map[remove_node.key]
        

        

# a <-> b <-> tail