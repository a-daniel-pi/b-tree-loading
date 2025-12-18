# This is the B tree implementation

class DataItem:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        
    def __str__(self):
        return str(self.key)

    def __repr__(self):
        return f"DataItem({str(self.key)})"

class BTree:
    def __init__(self, maxdegree):
        self.root = None # reference to the root node
        self.maxdegree = maxdegree # the number of keys that will cause a split
        
    def add(self, key, value):
        data = DataItem(key, value)
        if self.root == None:
            self.root = Bucket(self.maxdegree)
            self.root.keys = [data]
            self.root.is_leaf = True
            return
        # get to bottom of tree
        curBucket = self.root
        while not curBucket.is_leaf:
            # compare data.key and the values of curBucket.keyList
            targetLink = 0
            for key in curBucket.keys:
                if data.key < key: 
                    break
                targetLink += 1
            curBucket = curBucket.links[targetLink]
        size = curBucket.add(data, None)
        if size >= self.maxdegree:
            self.split_leaf_node(curBucket)
            
    def bulk_add(self, items):
        # The BTree must not have any elements inside it
        # the keys in items must be sorted as well
        self.root = Bucket(self.maxdegree)
        self.root.is_leaf = False
        cur_bucket = Bucket(self.maxdegree)
        cur_bucket.parent = self.root
        self.root.links.append(cur_bucket)
        for (key, value) in items:
            # Handle new bucket
            if len(cur_bucket.keys) >= (3*self.maxdegree)//4:
                left_bucket = cur_bucket
                cur_bucket = Bucket(self.maxdegree)
                cur_bucket.add(DataItem(key, value))
                # Add next and prev
                cur_bucket.prev = left_bucket
                left_bucket.next = cur_bucket
                # Fix parents
                cur_bucket.parent = left_bucket.parent
                cur_bucket.parent.links.append(cur_bucket)
                cur_bucket.parent.keys.append(key)
                split = len(cur_bucket.parent.keys)
                if split >= self.maxdegree: # Fix internal nodes if needed
                    self.split_internal_node(cur_bucket.parent)
            else: # Continue existing bucket
                cur_bucket.add(DataItem(key, value))
                
    def split_leaf_node(self, bucket): 
        newLeft = Bucket(self.maxdegree)
        newLeft.is_leaf = True
        middle = self.maxdegree//2
        # fix keys
        newLeft.keys = bucket.keys[:middle]
        bucket.keys = bucket.keys[middle:]
        if bucket.parent is None: # add new root if needed
            self.root = Bucket(self.maxdegree)
            self.root.is_leaf = False
            bucket.parent = newLeft.parent = self.root
            bucket.prev = newLeft
            newLeft.next = bucket
            self.root.keys = [bucket.keys[0].key]
            self.root.links = [newLeft, bucket]
            return
        # fix next and previous
        newLeft.parent = bucket.parent
        newLeft.next = bucket
        if(bucket.prev != None):
            bucket.prev.next = newLeft
            newLeft.prev = bucket.prev
        bucket.prev = newLeft
        split = bucket.parent.add(bucket.keys[0].key, newLeft)
        if split >= self.maxdegree: 
            self.split_internal_node(bucket.parent)

    def split_internal_node(self, bucket): 
        newLeft = Bucket(self.maxdegree)
        newLeft.is_leaf = False
        middle = self.maxdegree//2
        # fix keys and links
        newLeft.keys = bucket.keys[:middle]
        store = bucket.keys[middle]
        bucket.keys = bucket.keys[middle+1:]
        newLeft.links = bucket.links[:middle+1]
        bucket.links = bucket.links[middle+1:]
        # new parent
        for i in newLeft.links:
            i.parent = newLeft
        if bucket.parent == None: # add new root if needed
            self.root = Bucket(self.maxdegree)
            self.root.is_leaf = False
            bucket.parent = newLeft.parent = self.root
            self.root.keys = [store]
            self.root.links = [newLeft, bucket]
            return
        split = bucket.parent.add(store, newLeft)
        newLeft.parent = bucket.parent
        if split >= self.maxdegree: 
            self.split_internal_node(bucket.parent)
        
    def remove(self, key):
        if self.root == None:
            return -1 # no tree, nothing to remove
        curBucket = self.root
        keyBucket = None # storage for if we find the key early
        keyBucketIndex = 0
        
        while not curBucket.is_leaf:
            # compare key and the values of curBucket.keys
            targetLink = 0
            for bucketKey in curBucket.keys:
                if key == bucketKey: # right here, keep track of this node
                    keyBucket = curBucket
                    keyBucketIndex = targetLink
                    targetLink += 1
                    break
                if key < bucketKey: # already too far, do not increment
                    break
                targetLink += 1
            curBucket = curBucket.links[targetLink]
        
        # Fix for it the key is in an internal bucket
        if keyBucket != None:
            nextKey = self.find_next_key(curBucket)
            if nextKey != None:
                keyBucket.keys[keyBucketIndex] = nextKey
        
        # curBucket is now the correct leaf, where key *might* exist
        remove = curBucket.remove(key)
        # remove will either be -1 or a DataItem
        if remove == -1: # was not found
            return -1
        
        # the data was found
        # check if bucket is too small
        if len(curBucket.keys) < (self.maxdegree-1)//2:
            self.fix_leaf_bucket(curBucket) # bucket is too small
        return remove
        
    def find_next_key(self, bucket):
        # find the next key
        
        if len(bucket.keys) >= 2: # check if bucket is large enough
            return bucket.keys[1].key
        elif bucket.next != None:
            return bucket.next.keys[0].key
        return None
        
    def fix_keys(self, bucket):
        for i in range(1, len(bucket.links)):
            bucket.keys[i-1] = bucket.links[i].keys[0].key
            
    def fix_leaf_bucket(self, bucket):
        if self.root == bucket:
            return
        # if we are here, bucket is too small
        left_node, right_node, link_index = self.get_siblings(bucket)
        # TODO: implement all this
        # check if we can (make merge and steal seperate functions)
        if self.is_valid_steal(left_node): # steal from left
            self.steal_leaf(bucket, "left")
        elif self.is_valid_steal(right_node): # steal from right
            self.steal_leaf(bucket, "right")
        elif left_node != None: # merge to the left
            self.merge_leaf(left_node, bucket)
        else: # merge to the right
            self.merge_leaf(bucket, right_node)
            
    def is_valid_steal(self, bucket):
        if bucket == None:
            return False
        if len(bucket.keys) <= (self.maxdegree-1)//2:
            return False
        return True
            
    def steal_leaf(self, bucket, direction):
        target = 0
        for link in bucket.parent.links:
            if link == bucket:
                break
            target += 1
        if direction == "left":
            leftBucket = bucket.parent.links[target-1]
            # steal from end of leftBucket
            bucket.keys.insert(0, leftBucket.keys[-1])
            # correct parent
            bucket.parent.keys[target-1] = leftBucket.keys.pop().key
        else:
            rightBucket = bucket.parent.links[target+1]
            # steal from start of rightBucket
            bucket.keys.append(rightBucket.keys.pop(0))
            # correct parent
            bucket.parent.keys[target] = rightBucket.keys[0].key
    
    def get_siblings(self, bucket):
        # find a valid left and right sibling
        # also find where bucket is in the parent
        left_node = right_node = None
        
        target = 0
        for i in bucket.parent.links:
            if i==bucket:
                break
            target += 1
        
        # check siblings
        if target != 0:
            left_node = bucket.parent.links[target-1]
        if target != len(bucket.parent.links)-1:
            right_node = bucket.parent.links[target+1]
            
        return left_node, right_node, target
    
    def merge_leaf(self, leftBucket, rightBucket):
        leftBucket.keys.extend(rightBucket.keys)
        target = 0
        # find the bucket in parent
        for link in leftBucket.parent.links:
            if link == leftBucket:
                break
            target += 1
        # correct parent
        leftBucket.parent.keys.pop(target)
        leftBucket.parent.links.pop(target+1)
        # correct next and prev
        leftBucket.next = rightBucket.next
        if leftBucket.next:
            leftBucket.next.prev = leftBucket
        # check if bucket is too small
        if len(leftBucket.parent.keys) < (self.maxdegree-1)//2:
            self.fix_internal_bucket(leftBucket.parent) # bucket is too small
            
    def fix_internal_bucket(self, bucket):
        # bucket is too small
        if self.root == bucket:
            # if there are no links, there is no data
            if len(bucket.links) == 0:
                self.root = None
            # if there are no keys, make the only link the new root
            if len(bucket.keys) == 0:
                self.root = bucket.links[0]
            return
        left_node, right_node, linkIndex = self.get_siblings(bucket)
        # check if... 
        if self.is_valid_steal(left_node): # steal from left
            self.steal_internal(bucket, "left")
        elif self.is_valid_steal(right_node): # steal from right
            self.steal_internal(bucket, "right")
        elif left_node != None: # merge to the left
            self.merge_internal(left_node, bucket)
        else: # merge to the right
            self.merge_internal(bucket, right_node)
        
    def steal_internal(self, bucket, direction):
        target = 0
        for link in bucket.parent.links:
            if link == bucket:
                break
            target += 1
            
        if direction == "left":
            leftBucket = bucket.parent.links[target-1]
            # the parent key at target-1 insert to start of keys
            bucket.keys.insert(0, bucket.parent.keys[target-1])
            # the last link in left, pop it and insert to start of links
            bucket.links.insert(0, leftBucket.links.pop())
            bucket.links[0].parent = bucket
            # the last key in left, place it in the parent at target-1
            bucket.parent.keys[target-1] = leftBucket.keys.pop()
        else:
            rightBucket = bucket.parent.links[target+1]
            # the parent key at target-1 insert to start of keys
            bucket.keys.append(bucket.parent.keys[target])
            # the last link in right, pop it and insert to start of links
            bucket.links.append(rightBucket.links.pop(0))
            bucket.links[-1].parent = bucket
            # the last key in right, place it in the parent at target-1
            bucket.parent.keys[target] = rightBucket.keys.pop(0)
            
    def merge_internal(self, leftBucket, rightBucket):
        target = 0
        for link in leftBucket.parent.links:
            if link == leftBucket:
                break
            target += 1
        # we need one more key, so we steal it from the parent
        leftBucket.keys.append(leftBucket.parent.keys.pop(target))
        leftBucket.keys.extend(rightBucket.keys)
        leftBucket.links.extend(rightBucket.links)
        for link in rightBucket.links: # fix parent of links
            link.parent = leftBucket
        leftBucket.parent.links.pop(target+1)
        # check if bucket is too small
        if len(leftBucket.parent.keys) < (self.maxdegree-1)//2:
            self.fix_internal_bucket(leftBucket.parent) # bucket is too small
        

    def search(self, key):
        curBucket = self.root
        while not curBucket.is_leaf:
            # compare key and the values of curBucket.keys
            targetLink = 0
            for bucketKey in curBucket.keys:
                if key < bucketKey: # already too far, do not increment
                    break
                targetLink += 1
            curBucket = curBucket.links[targetLink]
        for item in curBucket.keys:
            if item.key == key:
                return item
        return -1
    
    def select_range(self, start, end):
        curBucket = self.root
        while not curBucket.is_leaf:
            # compare key and the values of curBucket.keys
            targetLink = 0
            for bucketKey in curBucket.keys:
                if start < bucketKey: # already too far, do not increment
                    break
                targetLink += 1
            curBucket = curBucket.links[targetLink]
        index = 0
        for item in curBucket.keys:
            if item.key >= start:
                break
            index += 1
        collection = []
        i = index
        if len(curBucket.keys)>=i: # Make sure we don't start at the end of a bucket
            curBucket = curBucket.next
            i = 0
            if curBucket == None:
                return []
        while curBucket.keys[i].key<end: # Continue until we reach end
            collection.append(curBucket.keys[i].value)
            i += 1
            if len(curBucket.keys)<=i: # Finished this bucket, go to the next one
                curBucket = curBucket.next
                i = 0
                if curBucket == None: # reach the end of the list, quit out
                    break
                
        return collection
    
class Bucket:
    def __init__(self, maxdegree):
        self.keys = [] # A list of Keys that are used to organize the data
        self.links = [] # A list of links potential child nodes
        self.parent = None # A link to the parent node
        self.is_leaf = True # A boolean indicating if the node is a leaf node (and thus holds the data in the keys)
        self.next = None # A link to the next leaf node in the chain
        self.prev = None
        self.maxdegree = maxdegree
        
    def add(self, item, leftLink=None):
        if self.is_leaf:
            targetIndex = 0
            for dataItem in self.keys:
                if item.key < dataItem.key: 
                    break
                targetIndex += 1
            self.keys.insert(targetIndex, item) 
            return len(self.keys)
        else:
            target = 0
            for key in self.keys:
                if item < key:
                    break
                target += 1
            self.keys.insert(target, item)
            self.links.insert(target, leftLink)
            return len(self.keys)

    def remove(self, key):
        target = -1
        for i, curItem in enumerate(self.keys):
            if curItem.key == key:
                target = i
                break
        if target == -1:
            return -1
        else:
            return self.keys.pop(target)