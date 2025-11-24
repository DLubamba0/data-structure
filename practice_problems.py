"""
Problem 1: Duplicate Tracker

You are given a collection of product IDs. Some IDs may appear more than once.
Write a function that returns True if any duplicates are found, and False otherwise.

Example:
Input: [10, 20, 30, 20, 40]
Output: True

Input: [1, 2, 3, 4, 5]
Output: False
"""

def has_duplicates(product_ids):
    """
    I chose a **set** because sets store only unique values and allow O(1) average-time
    lookup and insertion. As I iterate through the list, I check whether an ID
    is already in the set — if so, it’s a duplicate. Runtime: O(n).
    """
    seen = set()
    for pid in product_ids:
        if pid in seen:
            return True
        seen.add(pid)
    return False



"""
Problem 2: Order Manager

You need to maintain a list of tasks in the order they were added, and support removing tasks from the front.
Implement a class that supports add_task(task) and remove_oldest_task().

Example:
task_queue = TaskQueue()
task_queue.add_task("Email follow-up")
task_queue.add_task("Code review")
task_queue.remove_oldest_task() → "Email follow-up"
"""

from collections import deque

class TaskQueue:
    """
    I chose a **queue implemented using deque** because it provides O(1) insertion
    at the back and O(1) removal from the front. A normal list would make front-removal O(n),
    which becomes inefficient as the task list grows.
    """

    def __init__(self):
        self.queue = deque()

    def add_task(self, task):
        self.queue.append(task)

    def remove_oldest_task(self):
        if not self.queue:
            return None
        return self.queue.popleft()



"""
Problem 3: Unique Value Counter

You receive a stream of integer values. At any point, you should be able to return the number of unique values seen so far.

Example:
tracker = UniqueTracker()
tracker.add(10)
tracker.add(20)
tracker.add(10)
tracker.get_unique_count() → 2
"""

class UniqueTracker:
    """
    I chose a **set** because it automatically removes duplicates and supports O(1)
    average-time insertion and membership checks. Tracking unique values becomes
    as simple as storing every incoming value in a set and returning its length.
    Runtime: O(1) per add, O(1) for count.
    """

    def __init__(self):
        self.values = set()

    def add(self, value):
        self.values.add(value)

    def get_unique_count(self):
        return len(self.values)
