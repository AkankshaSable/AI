Q.1] Write a Program to Implement Tower of Hanoi using Python.

def hanoi(n, src, dest, aux):
    if n == 1:
        print("Move disk 1 from", src, "to", dest)
        return
    hanoi(n-1, src, aux, dest)
    print("Move disk", n, "from", src, "to", dest)
    hanoi(n-1, aux, dest, src)

hanoi(3, 'A', 'C', 'B')


Q.2] Write a Python program to implement Depth First Search algorithm. Refer the
following graph as an Input for the program.[Initial node=2,Goal node=7]


graph = {
    1: [2, 3],
    2: [4, 5],
    3: [6, 7],
    4: [],
    5: [],
    6: [],
    7: []
}

visited = []

def dfs(node):
    if node not in visited:
        print(node, end=" ")
        visited.append(node)
        for n in graph[node]:
            dfs(n)

dfs(2)

