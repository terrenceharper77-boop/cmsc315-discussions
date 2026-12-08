# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.

While completing this assignment, I got to practice how recursion works by breaking a problem into smaller versions of 
itself until reaching a base case. I also learned the difference between a set and a dictionary. Both use curly
braces, but a set stores only unique values, while a dictionary stores key-value pairs. A set made it easy to find 
duplicate values in a list.

My biggest challenge was simplifying my code. At first I wrote the merging logic directly inside merge_sort(), before
realizing it was the same code I had already written in merge(). Calling merge() from merge_sort() let me reuse that 
code and made the recursion easier to follow.Bubble sort and merge sort differ mostly in efficiency. Bubble sort 
compares and swaps neighbors, which takes O(n²) time, but it is simple to write and needs no extra memory beyond the
list itself. Merge sort splits the list in half recursively and merges the sorted halves, which takes O(n log n) time, 
but it needs extra memory for the new lists. Bubble sort works for small lists, while merge sort is the better choice
for large lists.