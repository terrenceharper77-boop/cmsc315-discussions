"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # create a copy of the list
    v2 =lst.copy()
    n = len(v2)

    for p in range(n -1):
        #compare neighboring values, skipping sorted ones
        for i in range(n -1 -p):
            #if the left values is right then they are not sorted
            if v2[i] > v2[i + 1]:
                #swap values
                v2[i], v2[i + 1]= v2[i + 1], v2[i]
    return v2

def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    #if list is 0 , or only contains one item then the list is already sorted
    if len(lst) <=1:
        return lst

    mid = len(lst) // 2 # left over integer gose to right half

    # recursive sorting
    l_sorted = merge_sort(lst[:mid])
    r_sorted = merge_sort(lst[mid:])


    result = merge(l_sorted,r_sorted)

    return result



def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    merged_result = []
    i = 0
    j = 0

    # if both list still has unsorted values, then continue until all values are sorted
    while i < len(left) and j < len(right):
    # Take the smaller front value. Using `<=` lets `left` go first when equal,
    # keeping equal items in their original order (Merge Sort stability).
        if left[i] <= right[j]:
            merged_result.append(left[i])
            i+=1
        else:
            merged_result.append(right[j])
            j += 1
    merged_result.extend(left[i:])
    merged_result.extend(right[j:])
    return merged_result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")

    numbers = [11,4,45,99,98,105,1]
    print("\n--Original List--")
    print(f"Numbers: ",numbers )

    bub = bubble_sort(numbers)
    mer = merge_sort(numbers)
    print("--Sorting--")
    print(f"Bubblesorting results: ", bub)
    print(f"Merge Sort results: ", mer)



    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")

    values= [123,432,322,4,5,33,22,50]

    print("\n--Original List--")
    print(f"values: ",values )

    bub_values = bubble_sort(values)
    mer_values = merge_sort(values)
    print("--Sorting--")
    print(f"Bubble-sorting results: ", bub_values)
    print(f"Merge-Sort results: ", mer_values)



    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    print("\n-Empty list test.")
    nappa = []
    print(f'Is list "nappa" empty: {nappa != None}')
    print("nappa Bubblesorted", bubble_sort(nappa))
    print ("Nappa Merge-sorted", merge_sort(nappa))
    print(" Bubble sort's loops run zero times because there are no "
          "pairs to compare. Merge sort hits its base case (len <= 1) right away. "
          "Both return an empty list without an error.")

    print("\n-already sorted list test")
    sorted_lst = [1, 2, 3, 4, 5, 6, 7]
    print('Values: ', sorted_lst)
    print(f'Is list sorted: {sorted_lst == sorted(sorted_lst)}')
    print("values Bubblesorted", bubble_sort(sorted_lst))
    print ("values Merge-sorted", merge_sort(sorted_lst))
    print("Bubble sort compares neighbors but never swaps, since "
          "every pair is already in order. Merge sort still splits and merges "
          "every piece, so it does the same amount of work as on any other list.")

    print("\n- reverse sorted list")
    reverse= sorted(sorted_lst, reverse = True)
    print('reverse list: ', reverse)
    print(f'Is list sorted in reverse: {reverse == sorted(reverse, reverse=True)}')
    print("reverse list Bubblesorted", bubble_sort(reverse))
    print ("reverse list Merge-sorted", merge_sort(reverse))
    print("This is bubble sort's worst case. Every comparison is out "
          "of order, so every comparison causes a swap. Merge sort's speed doesn't "
          "change. It still splits and merges the same way.")

    print("\n-list with duplicate values.")
    dup_lst = [9,8,1,8,7,1,2,5]
    dupes = {x for x in dup_lst if dup_lst.count(x) > 1}
    print("list with duplicates", dup_lst)
    print('Does this list have duplicate values:', "None" if dupes == 0 else dupes )
    print("duplicate list Bubblesorted", bubble_sort(dup_lst))
    print ("duplicate list Merge-sorted", merge_sort(dup_lst))
    print("Both sorts keep every duplicate and place equal values "
          "next to each other. Bubble sort only swaps when left > right, so equal "
          "values are never swapped. Merge sort uses <=, so on a tie the left "
          "value goes first. Both sorts are stable.")

    print("\n-one item list testt")
    one_item = [1]
    print('one item list:', one_item)
    print("one item list Bubblesorted", bubble_sort(one_item))
    print ("one item list Merge-sorted", merge_sort(one_item))
    print("A list with one item is already sorted. Bubble sort has "
         "no pairs to compare, and merge sort returns it right away from its "
         "base case.")




if __name__ == "__main__":
    main()