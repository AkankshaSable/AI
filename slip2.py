Q.1] Write a python program to remove punctuations from the given string?
import string
text = "Hello, World!!"
result = "".join(ch for ch in text if ch not in string.punctuation)
print(result)


Q.2] Write a Python program to implement Depth First Search algorithm. Refer the
following graph as an Input for the program. [Initial node=1,Goal node=8]. 
def dfs(graph, start, goal, visited=None):
    if visited is None:
        visited = set()

    visited.add(start)
    print(start, end=" ")

    if start == goal:
        return True

    for neighbor in graph[start]:
        if neighbor not in visited:
            if dfs(graph, neighbor, goal, visited):
                return True
    return False


graph = {
    1: [2, 3],
    2: [4, 5],
    3: [6],
    4: [],
    5: [7],
    6: [],
    7: [],
    8: []
}

dfs(graph, 1, 7)

