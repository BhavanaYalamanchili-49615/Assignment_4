
'''
Heapsort technique is the method of arranging numbers in a list based on the heapsort concept that involves constructing a max heap structure and comparing parent nodes to child nodes. 
One step at a time extracting the largest element and placing the values in a right order to create a sorted list.
'''

# Showing heapsort algorithm implementation
def heapify(arr, n, i):
    # Setting largest value as root element
    largest = i  
    
    # Finding left child index
    left = 2 * i + 1  
    
    # Finding right child index
    right = 2 * i + 2  

    # Checking left child larger than root
    if left < n and arr[largest] < arr[left]:
        # Updating largest value
        largest = left

    # Checking right child larger than current largest
    if right < n and arr[largest] < arr[right]:
        # Updating largest value
        largest = right

    # Checking largest value different from root
    if largest != i:
        # Swapping root value and largest value
        arr[i], arr[largest] = arr[largest], arr[i]  
        
        # Calling heapify again for affected subtree
        heapify(arr, n, largest)  

def heapsort(arr):
    # Calculating total number of elements
    n = len(arr)

    # Creating max heap structure
    for i in range(n // 2 - 1, -1, -1):
        # Applying heapify for each node
        heapify(arr, n, i)

    # Extracting elements one by one from heap
    for i in range(n - 1, 0, -1):
        # Swapping first element and last element
        arr[i], arr[0] = arr[0], arr[i]  
        
        # Applying heapify on root element
        heapify(arr, i, 0)  

# Creating example list
arr = [12, 11, 13, 5, 6, 7]

# Calling heapsort for sorting list
heapsort(arr)

# Printing sorted array
print("Sorted array:", arr)