Q.1] Write a python program to sort the sentence in alphabetical order.

sentence = "Python is easy to learn"
words = sentence.split()
words.sort()
print(" ".join(words))

Q.2] Write a Python program to implement Breadth First Search algorithm. Refer the
following graph as an Input for the program.[Initial node=1,Goal node=8]..


from collections import deque

graph = {
    1: [2, 3],
    2: [4, 5],
    3: [6, 7],
    4: [],
    5: [],
    6: [],
    7: [8],
    8: []
}

def bfs(start):
    visited = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node not in visited:
            print(node, end=" ")
            visited.append(node)
            queue.extend(graph[node])

bfs(1)

