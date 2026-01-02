#problem 1: 1 to 5 iterator
num = [1, 2, 3, 4, 5]
it = iter(num)
print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))

#problem 2: itertaor that gives even no.
num = [1, 2, 6, 4, 5]

it = iter(num)
while True:
    try: 
      value = next(it)
      if value % 2 == 0:
        print(value)
    
    except StopIteration:
       break
   

#problem 3: iterator that print character
name = "PYTHON"

it = iter(name)
print(next(it))
print(next(it))
print(next(it))
print(next(it))

#problem 4: generator that yields num from 1 to n n=3
def iterator():
   for n in range(1, 4):
      yield(n)

it = iterator()
print(next(it))
print(next(it))
print(next(it))

#problem 5: generator that yields even no.   
def even_no():
   for i in range(1, 10):
      if i % 2 == 0:
         yield i 

for x in even_no():
   print(x)

#problem 6: generator that yield square of num n=5
def sqaure():
   for i in range(1, 6):
      yield i*i

for x in sqaure():
    print(x)

#problem 7: generator that yield each word from the sentencee
def character_iter():
   sentence = "I love python"
   words = sentence.split(" ")

   for word in words:
      yield word

for i in character_iter():
   print(i)

