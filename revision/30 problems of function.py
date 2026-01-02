#problem 1: function that print hello world
def greet():
    print("Hello world!!")

greet()

#problem 2: function that print hello with a name
def greet(n):
    print("Hello,", n)

greet("Shruti!")

#problem 3:function that returns a square
def square(n):
    return n*n

s = square(2)
print(s)

#problem 4: function that checks if num is even or odd
def is_even(n):
    if n % 2 == 0:
        print(f"{n} is a even number.")

    else:
        print(f"{n} is odd number.")

is_even(5)

#problem 5: function that returns a sum of two numbers
def sum(a,b):
    return a + b

s = sum(5 , 8)
print(s)

#problem 6: function that returns the lenght of string
def length(name):
   print(len(name))

length("Rakesh")

#problem 7: function that returns largest of two numbers
def large_num(a,b):
    print(max(a, b))

large_num(8, 22)

#problem 8: function that return the area of rectangle
def area(l, b):
    return l*b

area_rect = area(6, 5)
print(area_rect)

#problem 9: function that concatenate two strings and return them
def concate(word_1, word_2):
    return (word_1 + word_2)

concatenation = concate("Jung" , "Kook")
print(concatenation)

#problem 10: function that takes a list and return first item
def first(num):
    return num[0]

num = [1, 2, 3]
first_item = first(num)
print(first_item)

#problem 11: function that counts vowel in a string
def count_vowel(name):
    vowels = "aeiouAEIOU"
    count = 0

    for i in name:
        if i in vowels:
            count += 1

    return count  

print(count_vowel("siddhi"))

#problem 12: function that returns the factorial of number
def factorial(n):
    if n == 0 or n == 1:
        return (1)

    else:
        return n * factorial(n-1)

print(factorial(4))

#problem 13 : function that return reverse of string
def reverse(name):
    rev_word = " "

    for i in name:
        rev_word = i + rev_word

    return rev_word

print(reverse("Sai"))

#problem 14: function that return max. number from the list
def maximum(nums):
    print(max(nums))

num = [2, 3, 4, 5]
maximum(num)

#problem 15: function that returns sum of all num in list  
def summation(nums):
   sum = 0

   for i in nums:
       sum += i

   return sum
nums = [2 ,5 ,7 ,3]
print(summation(nums))

#problem 16: function that returns all the even numbers from list
def even(num):
    even_num = [ ]

    for i in num:
        if i % 2== 0:
            even_num.append(i)
    
    return even_num

num = [1, 2, 3, 4, 5]
print(even(num))

#problem 17: function that convert celcius to farhenheit
def convert(value):
    return (value * 1.8) + 32

print(convert(2))

#problem 18: function that check if string is palindrome
def palindrome(name):
    palindrome_word = " "

    for i in name:
        palindrome_word = i + palindrome_word

    return(palindrome_word)

print(palindrome("Mahesh"))

#problem 19: function that counts how many times a num has appeared in the list  #write
def calc(nums , n):
    count = 0

    for i in nums:
        if i == n:
            count += 1

    return count

nums = [1, 2, 4, 2, 6, 2]
print(calc(nums , 2))
        
#problem 20: Write a function that returns the second largest number 
def second_large(nums):
   nums.sort(reverse = True)
   return num[1]
       
nums = [1, 3, 6, 8]
print(second_large(nums))

#problem 21: function that returns min and max from the list

def min_max(nums):
 return min(nums), max(nums)

nums = [4, 7, 32, 8]
print(min_max(nums))

#problem 23: function that merges two list and remove duplicates

def merge(num1 , num2):
    nums = num1 + num2
    set_nums = set(nums)

    return list(set_nums)

num1 = [1, 4, 7, 8]
num2 = [5, 1, 7, 4]
print(merge(num1, num2))

#problem 24: function that returns the longest word in a sentence

def long_word(sentence):
   words = sentence.split()
   longest = words[0]

   for word in words:
       if len(word) > len(longest):
           longest = word

   return (longest)

sentence = "hi there"
print(long_word(sentence))

#problem 25:function that remove special characters from the string
def remove(word):
    formatted = " "
    for i in word:
        if i.isalnum():
            formatted += i
    return formatted

print(remove("h@!!e&llo"))

#problem 26: function that take dict and return key with highest value

def high_value(d):
    l = sorted(d.items(), key= lambda x:x[1], reverse= True)
     
    return l[0]

d= {"a": 2, "b":7, "c":34}
print(high_value(d))

#problem 27: function that takes list of numbers and return a list of unique numbers
def unique_num(nums):

    return list(set(nums))

num= [1, 2,2, 3, 5, 6]
print(unique_num(num))

#problem 28: function that counts uppercase and lowercase letters separately

def count(word):
    count_upper = 0
    count_lower = 0

    for i in word:
        if i.isupper():
            count_upper += 1

        else: 
            count_lower += 1

    return count_lower, count_upper

word = "ShRuTi"
print(count(word))




