class ListNode:
    def __init__(self, key = None, value = None, prev = None, next = None):
        self.key = key
        self.val = value
        self.prev = prev
        self.next = next
    

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.dict = {}
        self.head = ListNode(-1)
        self.tail = ListNode(-2)
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def remove(self, key: int):
        node = self.dict[key]
    
        node.prev.next = node.next
        node.next.prev = node.prev
        del self.dict[key]
        return
        
    def insert(self, key: int, value: int):
        new = ListNode(key, value)
        
        curr_n = self.tail.prev
        
        self.tail.prev = new
        new.prev = curr_n
        new.next = self.tail
        curr_n.next = new
        
        self.dict[key] = new
        
    def get(self, key: int) -> int:
        if key not in self.dict:
            return -1
        val = self.dict[key].val
        self.remove(key)
        self.insert(key, val)
        return val
    
    def put(self, key: int, value: int) -> None:
            
        if key in self.dict:
            self.remove(key)
            
        elif len(self.dict) == self.capacity:
            lru = self.head.next.key
            self.remove(lru)
            
        self.insert(key,value)