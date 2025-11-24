# ------------------------------------------------------------
# Timed Challenge Problem (Chosen Automatically)
#
# 7. First Repeated Value
# Return the first value that repeats in the collection.
# Input: [1, 4, 3, 5, 3, 2, 1]
# Output: 3
# ------------------------------------------------------------

def first_repeated_value(nums):
    """
    I chose a **set** because it supports O(1) average-time lookup and insertion.
    As we scan through the list, we check whether we have seen the value before.
    The first value found that already exists in the set is the first repeated value.
    This runs in O(n) time and uses O(n) extra space.
    """
    seen = set()
    for n in nums:
        if n in seen:
            return n
        seen.add(n)
    return None


# ------------------------------------------------------------
# Reflection (200–300 words)
# ------------------------------------------------------------

"""
Reflection:

For this timed challenge, I chose the “First Repeated Value” problem because it is
a common interview question and directly tests the ability to select the correct
data structure for fast lookups. I selected a set as my primary structure because
it offers O(1) average-time membership checks. This means that as I iterate through
the list, I can immediately determine whether I have seen a value before without
performing a full search like I would with a list. This efficiency is the main
reason sets are preferred for problems involving duplication detection.

The time limit affected my approach because it forced me to focus on a solution
that was both simple and highly efficient. Under time pressure, it is better to
use well-understood structures (like sets) rather than building a custom data
structure or implementing something more complex than necessary. The straightforward
logic also reduces the chance of bugs — important when you don’t have long to debug.

One trade-off I accepted was the use of extra memory. A set requires additional
space proportional to the number of distinct elements. In environments where memory
is extremely limited, a different solution might be needed, such as sorting the list
first. However, sorting would cost O(n log n) time and could disrupt the original
order, making it a worse choice for this task. Under the constraints of speed,
clarity, and correctness, the set-based solution was the most practical option.
"""
