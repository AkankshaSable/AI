Q.1] Write a python program to remove punctuations from the given string. 


import string

text = "Hello, World!!"
result = "".join(ch for ch in text if ch not in string.punctuation)
print(result)

Q.2] Write a Python program to solve water jug problem. 2 jugs with capacity 5 gallon and
7 gallon are given with unlimited water supply respectively. The target to achieve is 4 gallon
of water in second jug.


def water_jug():
    x, y = 0, 0
    while True:
        print(x, y)
        if y == 4:
            break
        if x == 0:
            x = 5
        elif y == 7:
            y = 0
        else:
            pour = min(x, 7 - y)
            x -= pour
            y += pour

water_jug()

