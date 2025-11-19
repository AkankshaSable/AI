Q 1] Write a Python program to accept a string. Find and print the number of upper case
alphabets and lower case alphabets.
 text = input("Enter text: ")

upper = sum(1 for c in text if c.isupper())
lower = sum(1 for c in text if c.islower())

print("Uppercase:", upper)
print("Lowercase:", lower)

Q 2] Write a Python program to implement Depth First Search algorithm. Refer the
following graph as an Input for the program. [Initial node=1,Goal node=8]. 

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

visited = []

def dfs(node):
    if node not in visited:
        print(node, end=" ")
        visited.append(node)
        for n in graph[node]:
            dfs(n)

dfs(1)

