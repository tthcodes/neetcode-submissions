class Node:
    def __init__(self, key = None, val = None):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.begin = Node()
        self.end = Node()
        self.begin.next = self.end
        self.end.prev = self.begin

    def get(self, key: int) -> int:
        # should update LRU
        if key in self.cache:
            self.remove(self.cache[key])
            # val of key is the node itself
            self.insert_at_end(self.cache[key])

            # return cache val
            return self.cache[key].val

        else:
            return -1

    def put(self, key: int, value: int) -> None:

        if key in self.cache:
            self.cache[key].val = value 
            self.remove(self.cache[key])
            self.insert_at_end(self.cache[key])
        
        else:
            if len(self.cache) >= self.capacity:
                lru_node = self.begin.next
                self.remove(lru_node)
                del self.cache[lru_node.key]
            newNode = Node(key, value)
            self.cache[key] = newNode
            self.insert_at_end(newNode)
    
    def insert_at_end(self, node):
        prev_mru = self.end.prev
        prev_mru.next = node
        node.prev = prev_mru
        node.next = self.end
        self.end.prev = node
    
    def remove(self, node):
        # make each others neighbors set to each other

        node.prev.next = node.next 
        node.next.prev = node.prev


        
