##################################################
# 1. ARRAYS
##################################################

# Find Maximum Number

numbers = [10, 20, 5, 99, 45]

maximum = numbers[0]

for number in numbers:
    if number > maximum:
        maximum = number

print("Maximum:", maximum)


# Reverse Array

numbers = [1, 2, 3, 4, 5]

reversed_array = numbers[::-1]

print("Reversed:", reversed_array)


# Find Duplicates

numbers = [1, 2, 3, 2, 4, 5, 1]

duplicates = []

for number in numbers:
    if numbers.count(number) > 1 and number not in duplicates:
        duplicates.append(number)

print("Duplicates:", duplicates)


##################################################
# 2. STRINGS
##################################################

# Reverse String

text = "python"

print(text[::-1])


# Palindrome Check

text = "madam"

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")


# Count Vowels

text = "python programming"

vowels = "aeiou"

count = 0

for character in text:
    if character in vowels:
        count += 1

print("Vowel Count:", count)


##################################################
# 3. HASHMAP
##################################################

# Frequency Count

numbers = [1, 2, 2, 3, 3, 3]

frequency = {}

for number in numbers:
    frequency[number] = frequency.get(number, 0) + 1

print(frequency)


# Two Sum

numbers = [2, 7, 11, 15]

target = 9

seen = {}

for index, number in enumerate(numbers):
    difference = target - number

    if difference in seen:
        print([seen[difference], index])

    seen[number] = index


##################################################
# 4. SLIDING WINDOW
##################################################

# Maximum Sum Subarray

numbers = [1, 2, 3, 4, 5]

window_size = 3

maximum_sum = 0

for i in range(len(numbers) - window_size + 1):
    current_sum = sum(numbers[i:i + window_size])

    if current_sum > maximum_sum:
        maximum_sum = current_sum

print("Maximum Sum:", maximum_sum)


##################################################
# 5. TWO POINTERS
##################################################

# Sorted Two Sum

numbers = [1, 2, 4, 6, 10]

target = 8

left = 0
right = len(numbers) - 1

while left < right:
    current_sum = numbers[left] + numbers[right]

    if current_sum == target:
        print(left, right)
        break

    elif current_sum < target:
        left += 1

    else:
        right -= 1


##################################################
# 6. STACK
##################################################

# Valid Parentheses

text = "()[]{}"

stack = []

mapping = {
    ")": "(",
    "]": "[",
    "}": "{"
}

valid = True

for character in text:
    if character in mapping.values():
        stack.append(character)

    else:
        if not stack or stack.pop() != mapping[character]:
            valid = False

print(valid)


##################################################
# 7. QUEUE
##################################################

from collections import deque

queue = deque()

queue.append(1)
queue.append(2)
queue.append(3)

print(queue.popleft())


##################################################
# 8. RECURSION
##################################################

# Factorial

def factorial(number):
    if number == 1:
        return 1

    return number * factorial(number - 1)

print(factorial(5))


##################################################
# 9. LINKED LIST
##################################################

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


head = Node(10)

second = Node(20)

head.next = second

print(head.data)
print(head.next.data)


##################################################
# 10. TREES
##################################################

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


root = TreeNode(1)

root.left = TreeNode(2)
root.right = TreeNode(3)

print(root.value)


##################################################
# 11. BINARY SEARCH
##################################################

numbers = [1, 2, 3, 4, 5, 6, 7]

target = 5

left = 0
right = len(numbers) - 1

while left <= right:
    middle = (left + right) // 2

    if numbers[middle] == target:
        print("Found")
        break

    elif numbers[middle] < target:
        left = middle + 1

    else:
        right = middle - 1


##################################################
# 12. SORTING
##################################################

numbers = [5, 2, 8, 1, 3]

numbers.sort()

print(numbers)


##################################################
# 13. DYNAMIC PROGRAMMING
##################################################

# Fibonacci DP

dp = [0, 1]

for i in range(2, 10):
    dp.append(dp[i - 1] + dp[i - 2])

print(dp)


##################################################
# 14. HEAP
##################################################

import heapq

numbers = [4, 1, 7, 3, 8]

heapq.heapify(numbers)

print(heapq.heappop(numbers))


##################################################
# 15. GRAPHS
##################################################

graph = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": [],
    "D": []
}

visited = set()

def dfs(node):
    if node in visited:
        return

    visited.add(node)

    print(node)

    for neighbor in graph[node]:
        dfs(neighbor)

dfs("A")