class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        self.head = Node(0,0)
        self.tail = Node(0,0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):
        prev_node = node.prev
        next_node = node.next

        prev_node.next = next_node
        next_node.prev = prev_node
    def insert(self, node):
        last_node = self.tail.prev
        last_node.next = node

        node.prev = last_node

        self.tail.prev = node
        node.next = self.tail

    def get(self, key: int) -> int:
        #just get the key return that integer
        if key not in self.cache:
            return -1
        else:
            node = self.cache[key]
            # remove an insert to make this the latest node used
            self.remove(node)
            self.insert(node)

            return node.val

    def put(self, key: int, value: int) -> None:

        #updating a key value pair
        if key in self.cache:
            old_node = self.cache[key]
            # remove an insert to make this the latest node used
            self.remove(old_node)

        new_node = Node(key, value)
        self.cache[key] = new_node
        self.insert(new_node)
    
        #adding key value pair to cache
        if len(self.cache) > self.capacity:
            removing_node = self.head.next
            self.remove(removing_node)
            del self.cache[removing_node.key]


        
        
