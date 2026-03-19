Analysis of Heapsort and Priority Queues.

Overview

The two algorithms analyzed in this project use heaps

1. Heapsort: A comparison sorting algorithm which can be used to compare elements and sort them in O (n log n) time in a max-heap.
2. Priority Queue: This is a type of data structure that utilizes a max-heap to handle the tasks that have priorities with the top priority task being processed first.

Requirements

- Python 3.x
- numpy library 

Install the necessary libraries by:
pip install numpy

Running the Code

1. Clone the repository:
   git clone https://github.com/BhavanaYalamanchili-49615/Assignment_4

2. Heapsort code To execute the Heapsort algorithm:
   python heapsort.py

3. To run the Priority Queue:
   python priority_queue.py

Inputs

- Heapsort: Heapsort receives an array of numbers which are to be sorted.
- Priority Queue: Tasks are handled by this type of queue based on their characteristics such as task ID, priority, arrival time and deadline. Tasks are enqueued and the most important task enlisted.

Outputs

- Heapsort: It gives out a sorted list of elements.
- Priority Queue: Produces the most important task.

Summary of Findings

- Heapsort:
  - Time Complexity: All were O(n log n) (best, average, worst).
  - Space Complexity: O (1) as it is an in-place algorithm.
  - Use Case: Good when sorting large data volumes and the memory usage is an issue.

- Priority Queue:
  - Time Complexity:
    - Insert: O(log n)
    - Extract Max: O(log n)
    - Increase Key: O(log n)
    - is_empty: O(1)
  - Use Case: It can be used in real-time scheduling systems of tasks when they must be done in priority.

Applications

- Heapsort: Heapsort is an algorithm that is applied to problems where the memory efficiency is significant, and the time complexity is important, e.g. in embedded systems.
- Priority Queue: In task scheduling, event-based simulation, and such algorithms as the shortest path algorithm of Dijkstra, tasks of high priority are handled first.

Conclusion

Priority Queue and Heapsort are both effective algorithms with O 0 n log n time complexity. Heapsort is good when sorting out tasks whereas the Priority Queue is good when the task to be scheduled has different priorities. The two algorithms are space-efficient (space complexity=O(1)).

