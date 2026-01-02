#problem 1: create set from the list
num = [1, 2, 3, 4, 2, 3, 5]
num_set = set(num)
print(num_set)

#problem 2: create a set and add 4
num = {1, 2, 3}
num.add(4)
print(num)

#problem 3: update a set with multiple value:
num = {10, 20}
l = [30,40,50]
num1 = set(l)
print(num1)

print(num.union(num1))

#problem 4: remove 3 using .remove()
num = {1, 2, 3, 4}
num.remove(3)
print(num)

#problem 5: use discard to remove 10
num = {7, 8, 9}
num.discard(10)
print(num)

#problem 6: pop a element and print that element
num = {20, 40, 60}
a = num.pop()
print(a)

#problem 7: clear a set
num= {9, 8, 7}
num.clear()
print(num)

#problem 8: set union
a = {1, 2, 3}
b = {3, 4, 5}
print(a.union(b))

#problem 9: set intersection
A = {10, 20, 30}
B = {20, 40, 60}

print(A.intersection(B))

#problem 10: difference
a = {11, 22, 33}
b = {22, 44}

print(a.difference(b))

#problem 11: symmetrical difference
a ={1, 2, 3}
b= { 3, 4, 5}

print(a.symmetric_difference(b))

#problem 12: check subset
a = {1,2}
b = {1, 2, 3, 4}

print(a.issubset(b))

#problem 13: check superset
a = {1, 2, 3, 4}
b = {2, 3}

print(a.issuperset(b))

#problem 14: remove duplicate
num = [5, 5, 6, 7, 7, 8]
s = set(num)
print(s)

#problem 15: find common elements in set
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]

l1 = set(a)
l2 = set(b)

print(l1.intersection(l2))

#problem 16: union update
a = {1, 3, 5}
b = {5, 7, 9}

print(a.union(b))
print(a.update(b))

#problem 17:
a = {10, 20, 30, 40}
b ={20, 40, 60}

print(a.intersection(b))
print(a.intersection_update(b))

#problem 18: symmetrical difference
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a.symmetric_difference(b))
print(a.symmetric_difference_update(b))

#problem 19: difference update
a={2, 4, 6, 8, 10}
b = {4, 8}

print(a.difference(b))
print(a.difference_update(b))