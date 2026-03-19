'''
Priorities Queue The task id priority arrival time and deadline information are stored in a priority queue structure to manage task scheduling. 
Height ranking of tasks followed by first-out sequencing of the task with extraction of the task off the queue.

'''

# Defining task structure for storing task information
class Task:
    
    # Creating task with id priority arrival time and deadline
    def __init__(self, task_id, priority, arrival_time, deadline):
        self.task_id = task_id
        self.priority = priority
        self.arrival_time = arrival_time
        self.deadline = deadline

    # Comparing tasks based on priority for max heap
    def __lt__(self, other):
        # Returning higher priority task first
        return self.priority > other.priority


# Defining priority queue using heap
class PriorityQueue:
    
    # Creating empty heap list
    def __init__(self):
        self.heap = []

    # Inserting new task into heap
    def insert(self, task):
        # Adding task to heap
        self.heap.append(task)
        
        # Maintaining heap order using bubble up
        self._bubble_up(len(self.heap) - 1)

    # Removing task with highest priority
    def extract_max(self):
        
        # Checking heap empty condition
        if len(self.heap) == 0:
            return None
        
        # Swapping first and last elements
        self._swap(0, len(self.heap) - 1)
        
        # Removing highest priority task
        max_task = self.heap.pop()
        
        # Restoring heap order using bubble down
        self._bubble_down(0)
        
        # Returning removed task
        return max_task

    # Increasing priority of existing task
    def increase_key(self, task, new_priority):
        
        # Updating task priority
        task.priority = new_priority
        
        # Restoring heap order using bubble up
        self._bubble_up(self.heap.index(task))

    # Checking heap empty status
    def is_empty(self):
        return len(self.heap) == 0

    # Moving element upward to maintain heap order
    def _bubble_up(self, index):
        while index > 0 and self.heap[(index - 1) // 2] < self.heap[index]:
            
            # Swapping child with parent
            self._swap(index, (index - 1) // 2)
            
            # Updating index to parent position
            index = (index - 1) // 2

    # Moving element downward to maintain heap order
    def _bubble_down(self, index):
        
        # Calculating left child position
        left_child = 2 * index + 1
        
        # Calculating right child position
        right_child = 2 * index + 2
        
        # Setting largest element position
        largest = index

        # Checking left child larger than current element
        if left_child < len(self.heap) and self.heap[left_child] > self.heap[largest]:
            largest = left_child

        # Checking right child larger than current largest
        if right_child < len(self.heap) and self.heap[right_child] > self.heap[largest]:
            largest = right_child

        # Swapping elements when larger child found
        if largest != index:
            self._swap(index, largest)
            
            # Continuing heap adjustment
            self._bubble_down(largest)

    # Swapping two elements in heap
    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]


# Creating priority queue object
pq = PriorityQueue()

# Inserting tasks into priority queue
pq.insert(Task(1, 10, 2, 5))
pq.insert(Task(2, 15, 1, 4))
pq.insert(Task(3, 7, 3, 6))

# Extracting task with highest priority
max_task = pq.extract_max()

# Displaying task with highest priority
print(f"Task with highest priority: {max_task.task_id} with priority {max_task.priority}")