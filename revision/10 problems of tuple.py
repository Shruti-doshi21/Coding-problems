#problem 1: print first and last num of tuple
t = (10, 20, 0, 40, 50)
print(t[0])
print(t[-1])

#problem 2:count how many times 2 element appears in tuple
t = (1,2,2,3,2,4,2)
count_two = 0

for i in t:
    if i == 2:
        count_two += 1

print(count_two)

#problem 3:check if banana is present in the tuple
t = ("apple", "banana", "mango")

for i in t:
    if i == "banana":
        print("present")

#problem 4:convert a tuple into list and append 20 and then convert it back into tuple
t = (5,10,15)
l = list(t)
l.append(20)
print(l)
t1 = tuple(l)
print(t1)

#problem 5: find the index of c in tuple
t = ("a", "b", "c", "d")
print(t.index("c"))

#problem 6:unpack into three variable a, b ,c
t =(100, 200, 300)
t1 = list(t)
print(t1)
c = t1.pop()
print(c)
b = t1.pop()
a = t1.pop()
print(b, a)

#problem 7: join two tuple
t1 = (1,2,3)
t2 = (4,5,6)
l1 = list(t1)
l2 = list(t2)
l1.extend(l2)
print(l1)

#problem 8: reverse a tuple
t = (10, 20, 30, 40)
print(t[::-1])

#problem 9: find min and max
t = (4, 9, 1, 7, 3)
minimum = min(t)
maximum = max(t)

print(minimum)
print(maximum)

#problem 10: calculate total marks 90 + 85+ 92
marks  = (
    ("Math", 90)
    ("English", 85)
    ("Science", 92)
)

total = 0

for subject, score in marks:
    total += score

print(total)