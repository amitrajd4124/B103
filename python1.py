#1. Find the second-largest unique element in an array without using sort() or max().
def second_largest_unique(values):
    """Return the second-largest distinct value without sorting."""

    largest = second_largest = None
    has_largest = has_second = False

    for value in values:
        if not has_largest:
            largest = value
            has_largest = True

        elif value == largest:
            continue

        elif value > largest:
            second_largest = largest
            has_second = True
            largest = value

        elif not has_second or value > second_largest:
            second_largest = value
            has_second = True

    if not has_second:
        raise ValueError("At least two unique values are required")

    return second_largest

values = [10, 20, 5, 30, 20]

print("Second largest unique value:", second_largest_unique(values))


#Find all pairs in an array whose sum equals a given target.
def find_pairs(arr, target):
    seen = set()
    pairs = []

    for num in arr:
        complement = target - num

        if complement in seen:
            pairs.append((complement, num))

        seen.add(num)

    return pairs

arr = [2, 4, 3, 5, 7, 8, 1]
target = 9

result = find_pairs(arr, target)

print("Pairs:", result)


#Move all zeros to the end of an array without changing the order of other elements.
def move_zeros(arr):
    index = 0

    for num in arr:
        if num != 0:
            arr[index] = num
            index += 1

    while index < len(arr):
        arr[index] = 0
        index += 1

    return arr

arr = [0, 1, 0, 3, 12]

print("Output:", move_zeros(arr))

#. Find the missing number from an array containing numbers from 1 to N.

def find_missing_number(arr, n):
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)

    return expected_sum - actual_sum

arr = [1, 2, 4, 5, 6]
n = 6

result = find_missing_number(arr, n)

print("Missing number:", result)

#Find all duplicate elements in a list without using nested loops.

def find_duplicates(arr):
    seen = set()
    duplicates = set()

    for num in arr:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)

    return list(duplicates)

arr = [1, 2, 3, 2, 4, 5, 3, 6]

result = find_duplicates(arr)

print("Duplicates:", result)

#Find the first non-repeating character in a string.

def first_non_repeating_char(s):
    char_count = {}

    for char in s:
        char_count[char] = char_count.get(char, 0) + 1

    # Find the first character that appears only once
    for char in s:
        if char_count[char] == 1:
            return char

    return None

s = "swiss"

result = first_non_repeating_char(s)

print("First non-repeating character:", result)

#Check whether two strings are anagrams without using sorted()

def are_anagrams(str1, str2):

    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()

    
    if len(str1) != len(str2):
        return False

    char_count = {}

    for char in str1:
        char_count[char] = char_count.get(char, 0) + 1


    for char in str2:
        if char not in char_count:
            return False

        char_count[char] -= 1

        if char_count[char] < 0:
            return False

    return True

str1 = "listen"
str2 = "silent"

if are_anagrams(str1, str2):
    print("The strings are Anagrams")
else:
    print("The strings are Not Anagrams")

 # Merge two sorted arrays without using sort()
    
def merge_sorted_arrays(arr1, arr2):
    i = 0
    j = 0
    result = []

    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1

    while i < len(arr1):
        result.append(arr1[i])
        i += 1

    while j < len(arr2):
        result.append(arr2[j])
        j += 1

    return result


arr1 = [1, 3, 5, 7]
arr2 = [2, 4, 6, 8]

result = merge_sorted_arrays(arr1, arr2)

print("Merged array:", result)

# Rotate an array to the right by K positions.

def rotate_array(arr, k):
    n = len(arr)

    if n == 0:
        return arr

    k = k % n

    arr.reverse()

    arr[:k] = reversed(arr[:k])

    arr[k:] = reversed(arr[k:])

    return arr

arr = [1, 2, 3, 4, 5, 6, 7]
k = 3

result = rotate_array(arr, k)

print("Rotated array:", result)

# Find the intersection of two arrays, including duplicate occurrences.

def array_intersection(arr1, arr2):
    freq = {}
    result = []

    
    for num in arr1:
        freq[num] = freq.get(num, 0) + 1

    
    for num in arr2:
        if freq.get(num, 0) > 0:
            result.append(num)
            freq[num] -= 1

    return result


arr1 = [1, 2, 2, 3, 4, 5]
arr2 = [2, 2, 3, 3, 5]

result = array_intersection(arr1, arr2)

print("Intersection:", result)

# Find the maximum sum of a contiguous subarray.

def max_subarray_sum(arr):
    if not arr:
        raise ValueError("Array must not be empty")

    max_sum = arr[0]
    current_sum = arr[0]

    for num in arr[1:]:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)

    return max_sum

arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

result = max_subarray_sum(arr)

print("Maximum subarray sum:", result)

#Find the longest substring without repeating characters.

def longest_substring(s):
    char_index = {}
    start = 0
    max_length = 0
    longest = ""

    for end in range(len(s)):
        char = s[end]

        if char in char_index and char_index[char] >= start:
            start = char_index[char] + 1

        char_index[char] = end

        if end - start + 1 > max_length:
            max_length = end - start + 1
            longest = s[start:end + 1]

    return longest



s = "abcabcbb"

result = longest_substring(s)

print("Longest substring:", result)
print("Length:", len(result))

#

# Find the longest common prefix among multiple strings.
def longest_common_prefix(strings):
    if not strings:
        return ""
    prefix = strings[0]
    for text in strings[1:]:
        while not text.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


#Group strings into anagram groups.
def group_anagrams(strings):
    groups = {}
    for text in strings:
        key = tuple(sorted(text))
        groups.setdefault(key, []).append(text)
    return list(groups.values())


#Find the Kth largest element in an unsorted array.
def kth_largest(nums, k):
    if not 1 <= k <= len(nums):
        raise ValueError("k must be between 1 and the array length")
    values = list(nums)
    target = len(values) - k
    left, right = 0, len(values) - 1
    while left <= right:
        pivot = values[right]
        i = left
        for j in range(left, right):
            if values[j] <= pivot:
                values[i], values[j] = values[j], values[i]
                i += 1
        values[i], values[right] = values[right], values[i]
        if i == target:
            return values[i]
        if i < target:
            left = i + 1
        else:
            right = i - 1


#Check balanced brackets using a stack.
def has_balanced_parentheses(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
    return not stack


#Find all contiguous subarrays whose sum equals a target.
def subarrays_with_sum(nums, target):
    prefix_positions = {0: [-1]}
    result = []
    prefix = 0
    for end, value in enumerate(nums):
        prefix += value
        for start_before in prefix_positions.get(prefix - target, []):
            result.append(nums[start_before + 1:end + 1])
        prefix_positions.setdefault(prefix, []).append(end)
    return result


#Merge overlapping intervals.
def merge_intervals(intervals):
    merged = []
    for start, end in sorted(intervals):
        if not merged or start > merged[-1][1]:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)
    return merged


#Search for an element in a rotated sorted array (distinct values).
def search_rotated(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        elif nums[mid] < target <= nums[right]:
            left = mid + 1
        else:
            right = mid - 1
    return -1


#Find the longest consecutive sequence in an unsorted array.
def longest_consecutive(nums):
    values = set(nums)
    longest = 0
    for value in values:
        if value - 1 not in values:
            end = value
            while end in values:
                end += 1
            longest = max(longest, end - value)
    return longest


#Find trapped rainwater between elevation bars.
def trapped_rainwater(heights):
    left, right = 0, len(heights) - 1
    left_max = right_max = water = 0
    while left < right:
        if heights[left] <= heights[right]:
            left_max = max(left_max, heights[left])
            water += left_max - heights[left]
            left += 1
        else:
            right_max = max(right_max, heights[right])
            water += right_max - heights[right]
            right -= 1
    return water


#Median of two sorted arrays in O(log(min(m, n))).
def median_two_sorted_arrays(first, second):
    if len(first) > len(second):
        first, second = second, first
    if not first and not second:
        raise ValueError("Both arrays cannot be empty")
    m, n = len(first), len(second)
    low, high = 0, m
    while low <= high:
        cut_first = (low + high) // 2
        cut_second = (m + n + 1) // 2 - cut_first
        left_first = float("-inf") if cut_first == 0 else first[cut_first - 1]
        right_first = float("inf") if cut_first == m else first[cut_first]
        left_second = float("-inf") if cut_second == 0 else second[cut_second - 1]
        right_second = float("inf") if cut_second == n else second[cut_second]
        if left_first <= right_second and left_second <= right_first:
            if (m + n) % 2:
                return max(left_first, left_second)
            return (max(left_first, left_second) + min(right_first, right_second)) / 2
        if left_first > right_second:
            high = cut_first - 1
        else:
            low = cut_first + 1
    raise ValueError("Inputs must be sorted")


#Find the maximum product of a contiguous subarray.
def max_product_subarray(nums):
    if not nums:
        raise ValueError("Array must not be empty")
    current_max = current_min = answer = nums[0]
    for value in nums[1:]:
        if value < 0:
            current_max, current_min = current_min, current_max
        current_max = max(value, current_max * value)
        current_min = min(value, current_min * value)
        answer = max(answer, current_max)
    return answer


#Find the smallest missing positive integer in an unsorted array.
def first_missing_positive(nums):
    values = set(nums)
    candidate = 1
    while candidate in values:
        candidate += 1
    return candidate


#Count contiguous subarrays whose sum equals K.
def count_subarrays_with_sum(nums, k):
    frequencies = {0: 1}
    prefix = count = 0
    for value in nums:
        prefix += value
        count += frequencies.get(prefix - k, 0)
        frequencies[prefix] = frequencies.get(prefix, 0) + 1
    return count


#Return one longest increasing subsequence.
def longest_increasing_subsequence(nums):
    if not nums:
        return []
    tails, tail_indices = [], []
    previous = [-1] * len(nums)
    from bisect import bisect_left
    for i, value in enumerate(nums):
        position = bisect_left(tails, value)
        if position:
            previous[i] = tail_indices[position - 1]
        if position == len(tails):
            tails.append(value)
            tail_indices.append(i)
        else:
            tails[position] = value
            tail_indices[position] = i
    result = []
    index = tail_indices[-1]
    while index != -1:
        result.append(nums[index])
        index = previous[index]
    return result[::-1]


#Minimum coins needed to make an amount; return -1 if impossible.
def coin_change(coins, amount):
    if amount < 0:
        return -1
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0
    for value in range(1, amount + 1):
        for coin in coins:
            if coin > 0 and coin <= value:
                dp[value] = min(dp[value], dp[value - coin] + 1)
    return dp[amount] if dp[amount] <= amount else -1


#Determine whether a string can be segmented into dictionary words.
def word_break(text, words):
    words = set(words)
    reachable = [False] * (len(text) + 1)
    reachable[0] = True
    for end in range(1, len(text) + 1):
        reachable[end] = any(
            reachable[start] and text[start:end] in words
            for start in range(end)
        )
    return reachable[-1]


#Minimum jumps to reach the last index; return -1 if unreachable.
def min_jumps(nums):
    if len(nums) <= 1:
        return 0
    jumps = current_end = farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == current_end:
            if farthest <= i:
                return -1
            jumps += 1
            current_end = farthest
            if current_end >= len(nums) - 1:
                return jumps
    return -1


#Maximum stock profit with multiple buy/sell transactions.
def max_stock_profit(prices):
    return sum(max(0, prices[i] - prices[i - 1]) for i in range(1, len(prices)))


#LRU cache with O(1) get and put.
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        if capacity < 0:
            raise ValueError("Capacity cannot be negative")
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if self.capacity == 0:
            return
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


#Min Stack with O(1) push, pop, top, and getMin.
class MinStack:
    def __init__(self):
        self.stack = []
        self.minimums = []

    def push(self, value):
        self.stack.append(value)
        if not self.minimums or value <= self.minimums[-1]:
            self.minimums.append(value)

    def pop(self):
        if not self.stack:
            raise IndexError("pop from empty stack")
        value = self.stack.pop()
        if value == self.minimums[-1]:
            self.minimums.pop()
        return value

    def top(self):
        if not self.stack:
            raise IndexError("top from empty stack")
        return self.stack[-1]

    def getMin(self):
        if not self.minimums:
            raise IndexError("minimum from empty stack")
        return self.minimums[-1]


#Count islands in a 2D grid (land is 1/'1'; grid is not modified).
def count_islands(grid):
    if not grid or not grid[0]:
        return 0
    rows, cols = len(grid), len(grid[0])
    visited = set()
    islands = 0
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] not in (1, "1") or (row, col) in visited:
                continue
            islands += 1
            stack = [(row, col)]
            visited.add((row, col))
            while stack:
                r, c = stack.pop()
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if (0 <= nr < rows and 0 <= nc < cols
                            and grid[nr][nc] in (1, "1")
                            and (nr, nc) not in visited):
                        visited.add((nr, nc))
                        stack.append((nr, nc))
    return islands


#Dijkstra shortest distances from source; graph maps nodes to (neighbor, weight).
def dijkstra(graph, source):
    import heapq
    distances = {source: 0}
    queue = [(0, source)]
    while queue:
        distance, node = heapq.heappop(queue)
        if distance != distances[node]:
            continue
        for neighbor, weight in graph.get(node, []):
            if weight < 0:
                raise ValueError("Dijkstra's algorithm requires nonnegative weights")
            candidate = distance + weight
            if candidate < distances.get(neighbor, float("inf")):
                distances[neighbor] = candidate
                heapq.heappush(queue, (candidate, neighbor))
    return distances


#Cycle detection for directed and undirected adjacency-list graphs.
def has_directed_cycle(graph):
    state = {}

    def visit(node):
        if state.get(node) == 1:
            return True
        if state.get(node) == 2:
            return False
        state[node] = 1
        for neighbor in graph.get(node, []):
            if visit(neighbor):
                return True
        state[node] = 2
        return False

    return any(visit(node) for node in graph if state.get(node, 0) == 0)


def has_undirected_cycle(graph):
    visited = set()

    def visit(node, parent):
        visited.add(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                if visit(neighbor, node):
                    return True
            elif neighbor != parent:
                return True
        return False

    return any(visit(node, None) for node in graph if node not in visited)


#Topological ordering of a DAG; raises ValueError if a cycle exists.
def topological_sort(graph):
    indegree = {node: 0 for node in graph}
    for neighbors in graph.values():
        for neighbor in neighbors:
            indegree[neighbor] = indegree.get(neighbor, 0) + 1
    queue = [node for node, degree in indegree.items() if degree == 0]
    order = []
    while queue:
        node = queue.pop()
        order.append(node)
        for neighbor in graph.get(node, []):
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    if len(order) != len(indegree):
        raise ValueError("Graph contains a cycle")
    return order


#Return all solutions to the N-Queens problem as column positions per row.
def solve_n_queens(n):
    if n < 0:
        raise ValueError("n cannot be negative")
    solutions = []
    placement = []
    columns, diagonals_down, diagonals_up = set(), set(), set()

    def place(row):
        if row == n:
            solutions.append(placement.copy())
            return
        for col in range(n):
            if (col in columns or row - col in diagonals_down
                    or row + col in diagonals_up):
                continue
            columns.add(col)
            diagonals_down.add(row - col)
            diagonals_up.add(row + col)
            placement.append(col)
            place(row + 1)
            placement.pop()
            columns.remove(col)
            diagonals_down.remove(row - col)
            diagonals_up.remove(row + col)

    place(0)
    return solutions


#Generate unique permutations of a string or sequence.
def unique_permutations(items):
    values = list(items)
    values.sort()
    result = []
    used = [False] * len(values)
    current = []

    def generate():
        if len(current) == len(values):
            result.append("".join(current) if isinstance(items, str) else current.copy())
            return
        for i, value in enumerate(values):
            if used[i] or (i and value == values[i - 1] and not used[i - 1]):
                continue
            used[i] = True
            current.append(value)
            generate()
            current.pop()
            used[i] = False

    generate()
    return result


#Binary tree node and preorder serialization/deserialization.
class TreeNode:
    def __init__(self, value=0, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def serialize_tree(root):
    values = []

    def encode(node):
        if node is None:
            values.append("#")
            return
        values.append(str(node.value))
        encode(node.left)
        encode(node.right)

    encode(root)
    return ",".join(values)


def deserialize_tree(data):
    values = iter(data.split(","))

    def decode():
        value = next(values)
        if value == "#":
            return None
        node = TreeNode(int(value))
        node.left = decode()
        node.right = decode()
        return node

    return decode()


#Lowest common ancestor in a binary tree (nodes are compared by identity).
def lowest_common_ancestor(root, first, second):
    if root is None or root is first or root is second:
        return root
    left = lowest_common_ancestor(root.left, first, second)
    right = lowest_common_ancestor(root.right, first, second)
    if left is not None and right is not None:
        return root
    return left if left is not None else right