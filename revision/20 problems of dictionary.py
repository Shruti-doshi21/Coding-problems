#problem 1: create a dict with three key value pairs
students = {
    "name": "sai",
    "age": 21,
    "city": "mumbai"
}

print(students)

#problem 2: access the values
d = { "a" : 1, "b" : 2, "c" : 3}
print(d["b"])

#problem 3: add new key value pair
d = { "a" : 1, "b" : 2, "c" : 3}
d["d"] = 4
print(d["d"])

#problem 4: check if key exists
person  = {"name": "Tony", "age": 25}
print(person["age"])

#problem 5: loop through the dictionary
person  = {"name": "Tony", "age": 25}
for k in person:
    print(k)

for v in person.values():
    print(v)

#problem 6: delete a key
person  = {"name": "Tony", "age": 25}
del person["age"]
print(person)

#problem 7: count character frequency
# word = input("Enter a word: ")
# frequency = { }

# for i in word:
#     values = word.count(i)
#     frequency[i] = values

# print(frequency)

#problem 8: count word frequency
# sentence = input("Enter a sentence: ").lower()
# words = sentence.split()
# print(words)
# frequency = { }

# for word in words:
#     values = words.count(word)
#     frequency[word] = values

# print(frequency)

#problem 9: merge two dictionary
d1 = {"a":1, "b": 2}
d2 = {"c": 3, "d":4}
d1.update(d2)
print(d1)

#prooblem 10: use dictionary comprehension
d = {x:x*x for x in range(1, 5)}
print(d)

#problem 11: get max value
scores = {"rahul" : 80, "neha": 95, "amit": 70}

print(max(scores.values()))

#problem 12: sort dictionary by keys
d = {"b": 2, "a":1, "c":3}
print(sorted(d))

#problem 13:sort dictionary by value(descending)
d = {"b": 2, "a":1, "c":3}
print(sorted(d.items(), key=lambda x:x[1], reverse=True))

#problem 14: find key for value 95   
d = {"a": 10, "b": 20, "c": 95}

for k,v in d.items():
    if v == 95:
      print(k)

#problem 15: convert two list in dictionary  #write
keys = ["name", "age", "city"]
value = ["John", 25, "Mumbai"]
d = { }

for i in range(len(keys)):
    d[keys[i]] = value[i]

print(d)

#problem 16: Invert dictionary (swap keys with value) 
d = {"a":1, "b": 2, "c":3}
d1 = { }

for k,v in d.items():
    d1[v] = k

print(d1)

#problem 17: access nested dictionary
student = {"name" : "riya", "marks" : {"math": 90, "science": 85}}
print(student["marks"]["science"])



