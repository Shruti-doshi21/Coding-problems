#problem 1:take a num and print whether it is odd or even

# num = int(input("Enter a number: "))

# if num % 2 == 0:
#     print("Its even")

# else:
#     print("Odd")

#problem 2: Take two numbers and print which one is larger
# a = int(input("Enter two number: "))
# b = int(input("Enter two number: "))

# if a>b :
#     print(a, "is big.")
# else:
#     print(b, "is big")

#problem 3: take a num and count how many digits it has using loop
# num = input("Enter a number: ")
# count_digits = 0

# for i in num:
#     count_digits += 1

# print(count_digits)

#problem 4: input n and print sum of 1, 2, ...n using loop
# num = int(input("Enter a number: "))
# total = 0

# for i in range(1, num +1):  #range(start, end)
#     total += i

# print(total)

#problem 5:input n and print its table till 10

# num = int(input("Enter a number: "))

# for i in range(1, 11):
#     print(num, "*", i, "=", num*i)

#problem 6: print the sum of all even number from 1 to n
# num = int(input("Enter a number: "))
# total = 0

# for i  in range(2, num +1):
#     if i % 2 == 0:
#        total += i

# print(total)

#problem 7: input 1234 and reverse it to 4321
# num = input("Enter a num: ")
# reverse = " "

# for i in num:
#     reverse = i + reverse

# print(reverse)

#problem 8: count vowels in string hello world
word = "hello world"
w = word.replace(" ", "")
print(w)
vowels = ['a', 'i','e', 'o', 'u']
count_vowel = 0

for i in word:
    if i in vowels:
        count_vowel += 1

print("Vowel =", count_vowel)

#problem 9: traverse through the list and find biggest element
num = [1, 2, 3, 4]
maximum = num[0]   #cuz we assume that we dont know the list and we need a start point to compare

for i in num:
     if i > maximum:
         maximum = i

print("The biggest number in the list is ", maximum)

#problem 10: check if a number is prime number in the loop
# n = int(input("Enter a number: "))

# if n <= 1 :
#     print("Its not a prime number.")

# else:
#     is_prime = True

# for i in range(2, int(n*0.5) + 1):
#     if n % 1 == 0:
#         is_prime = False
#         break
       
# if is_prime:
#     print(n, "is a prime number.")

# else:
#     print(n, "is a not prime number.")

#problem 11: print all the factors of n    
# num = int(input("Enter a number: "))
# factors = [ ]

# for i in range(1, num + 1):
#     if i % num == 0:
#       factors.append(i)
    
# print(factors)

#problem 12: input 538 and add the digits to get output 16
# num = input("Enter a number: ")
# total = 0

# for i in num:
#     total += int(i)    

# print("Sum of digits is:", total)

#problem 13: palindrome num check if number read same forward and backward
# num = input("Enter a number: ")
# palindrome = " "

# for i in num:
#    palindrome = i + palindrome
   
# print(palindrome)

# if num == palindrome:
#      print(num, "is palindrome")

# else:
#     print(num, "not palindrome")

#problem 14: count words in string without split. Input = i love python, output = 3
# sentence = input("Enter a sentence: ")
# count_words = 0

# count = sentence.count(" ")
# print(count + 1)

#problem 15: pattern right printing: 4 rows and 1, 2, 3, 4 star

for row in range(4):
    for col in range(row):
        print("*", end = "")
    print()

#problem 16: pattern inverted triangle: 4 row , 4,3,2,1 star
for row in range(4):
    for col in range(4 - row):   
        print("*", end = "")
    print()

#problem 17: use loop to print last to first
num = [1, 2, 3, 4, 5]

num.reverse()

print(num)

#problem 18: find duplicates in the list
num = [1, 2, 3, 2, 1]
new_num = [ ]

for i in num:
  if i not in new_num:
    new_num.append(i)

print(new_num)
    
#problem 19: input a list and print sum of positive and negative num separately
num = [5, -2, 3, 5, -1, -3]
count_positives = 0
count_negatives = 0

for i in num:
    if i > 0:
        count_positives += i
    else:
        count_negatives += i

print(count_positives)
print(count_negatives)

#problem 20: number pyramid pattern    #write
for rows in range(1, 5):
    for col in range(1, rows + 1):
       print(col, end="")
    print()

#problem 21: longest word in a sentence
sentence = "python is very powerful"
longest_word = " "
current_word = " "

for words in sentence:
    if words != " ":
        current_word += words

    else:
        if len(current_word) > len(longest_word):
            longest_word = current_word
            current_word = " "
        
if len(current_word) > len(longest_word):
    longest_word = current_word

print(longest_word)
