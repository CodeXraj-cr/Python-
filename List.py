marks=['Raj',20,'Bca',2025]

print(marks)
marks[0]= 'Rahul'

print(marks)

print(marks[0:2])


 # In Built Function for List


# list=[1,2,3]
# list.append()
# list.sort()
# list.sort()
# list.reverse()
# list.sort(reverse=True)
# list.insert(idx,el)
# list.remove()





"""
THEORY: PYTHON LISTS (CORE CONCEPTS)
------------------------------------
1. What is a list?
   - An ordered, mutable (changeable), and indexed collection of items.
   - Written inside square brackets: items = [10, "apple", True]
   - Can hold mixed data types and duplicate values.

2. Indexing & Slicing
   - Indexing starts at 0 from the left (first item) and -1 from the right (last item).
   - Slicing [start:stop:step] extracts a sub-list without changing the original list
     (stop index is exclusive).

3. Mutability & Aliasing
   - Because lists are mutable, assigning `b = a` points both names to the SAME list
     in memory. Changing `b` also changes `a`.
   - Use `b = a.copy()` or `list(a)` when you want a separate shallow copy.

4. Methods vs. Built-in Functions
   - List methods (e.g., list.append(), list.sort(), list.pop()) are called with dot
     notation and usually modify the list in place.
   - Built-in functions (e.g., len(), sum(), min(), max(), sorted()) take the list
     as an argument and usually compute a value or return a new list.
"""

# --- Quick CLI Practice ---

# Create and inspect a list
nums = [30, 10, 20, 10]
print("Original:", nums)
print("Length:", len(nums), "| Min:", min(nums), "| Max:", max(nums), "| Sum:", sum(nums))

# Slicing (index 1 up to 3 -> items at index 1 and 2)
print("Slice [1:3]:", nums[1:3])

# Mutating methods (change `nums` in place)
nums.append(40)       # Add 40 at the end
nums.insert(1, 15)    # Insert 15 at index 1
nums.remove(10)       # Remove first occurrence of 10
last_item = nums.pop()# Remove and return last item
nums.sort()           # Sort ascending in place

print("After updates:", nums, "| Popped:", last_item)

# Non-mutating built-in `sorted()` vs in-place `sort()`
unsorted = [3, 1, 2]
print("New sorted list:", sorted(unsorted))
print("Original still:", unsorted)

