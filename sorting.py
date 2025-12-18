def heapSort(ls, cmp):
    # step 1: transform list into heap
    starting_point = (len(ls)//2) - 1
    for i in range(starting_point, -1, -1):
        heapify(ls, i, len(ls)-1, cmp)
    # we have a max-heap
    for i in range(len(ls)-1, 0, -1):
        ls[i], ls[0] = ls[0], ls[i]
        heapify(ls, 0, i-1, cmp)

def heapify(ls, index, end, cmp):
    left = index*2+1
    right = index*2+2
    
    largest = index
    if left <= end and cmp(ls[left], ls[largest])>0:
        largest = left
    if right <= end and cmp(ls[right], ls[largest])>0:
        largest = right
        
    if largest != index:
        ls[largest], ls[index] = ls[index], ls[largest]
        heapify(ls, largest, end, cmp) # recursively update downward