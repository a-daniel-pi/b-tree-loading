class DataItemEntry:
    def __init__(self, key, item):
        self.item = item
        self.key = key
        self.next = None
        
    def __repr__(self):
        return f"{self.item} -> {self.next}"
        
class HashTable:
    def __init__(self, length):
        self.ls = [None] * length
        self.length = length
        self.collisions = 0
        self.unused = length
        
    def add(self, item, key):
        index = getHash(key)%self.length
        if self.ls[index]:
            self.resolveCollision(key, item, index)
        else:
            self.ls[index] = DataItemEntry(key, item)
            self.unused -= 1
            
    def resolveCollision(self, key, item, index):
        self.collisions += 1
        current = self.ls[index]
        while current.next != None:
            current = current.next
        current.next = DataItemEntry(key, item)
        
    def get(self, key):
        index = getHash(key) % self.length
        current = self.ls[index]
        results = []
        while current != None:
            if current.key == key:
                results.append(current.item)
                current = current.next
            else:
                current = current.next
        return results
        
def getHash(key):
    p = 10067
    a = 2
    result = 0
    for n, i in enumerate(key):
        result += ord(i)*pow(a, n, p)
    return result