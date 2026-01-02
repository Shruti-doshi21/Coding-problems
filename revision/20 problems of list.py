#problem 1 : sum of all the num in list
num = [1, 2, 3, 4, 5]

print(sum(num))

#problem 2 : fins max and min in that list
num = [1, 2, 3, 4, 5]

print("Maximum:", max(num), "Minimun:", min(num))

#problem 3: how many times a given number has occured
num = [1, 2, 2, 4, 5, 1]
dic = { }

for i in num:
    value = num.count(i)
    dic[i] = value

print(dic)

#problem 4 : remove duplicates from the list
num = [1, 2, 2, 4, 5, 1]
num1 = [ ]

for i in num:
    if i not in num1:
        num1.append(i)   #as this is list we use append
                        #but using string we couldnt apend so we used += i in that empty string variable

print(num1)

#problem 5: reverse a list without using slicing or reverse
num = [1, 2, 3, 4, 5]
reverse = [ ]

for i in range(len(num) - 1, -1, -1):    
    reverse.append(num[i])

print(reverse)

#problem 6: find second largest number:
num = [1, 2, 3, 4, 5]
num.sort(reverse= True)
num.pop(0)
print(num)
print(num[0])

# problem 7: check if list is sorted in ascending order and return True
num = [1, 2, 3, 4, 5]

is_sorted = True

for i in range(len(num) - 1):      #length is no. of elemet and always begin with 1
    #len = 5 -1 = 4 which in turn equals to index so all index get checked
    #index begins at zero
   if num[i] > num[i+1]:
    is_sorted = False
    break

print(is_sorted)
#here we are lookng for any place where it is decreasing
#if it decreases its not asccending
#if it never increases its ascending
  

num =[1 ,2 ,3 ,4 ,5]

is_sorted = True
for i in range(len(num) - 1):
   if num[i] > num[i+1] :    
      is_sorted = False
      break

print(is_sorted)

#problem 8: separate even and odd number into two new list:
num = [1,2,3,4,5,6]
even_num = [ ]
odd_num = [ ]

for i in num:
   if i % 2== 0:
      even_num.append(i)

   else:
      odd_num.append(i)

print(even_num)
print(odd_num)

#problem 9 :combine two list without using + operator:
l1 = [1,2,3]
l2 = [4,5,6]

l1.extend(l2)
print(l1)

#problem 10: find common elements between two list
l1 = [1, 2, 3, 4]
l2 = [2, 4, 6, 7]
common = [ ]

for i in l1:
   if i in l2 and i not in common:   #i in l1 and if i in l2 only then it enters in common
      common.append(i)

print(common)
      
#problem 11: given a value remove all the occurence from a list
num = [1 ,2 , 3 ,4, 5]
value = 2
num1 = [ ]

for i in num:
   if i != value:
      num1.append(i)

print(num1)
      
#problem 12: given a list of integers count positive, negative and zero
num = [1,-2,0,-6,1,0,-3]
positive = 0
negative = 0
zero = 0
 
for i in num:
   if i > 0 :
      positive += 1
   elif i < 0 :
      negative += 1
   else:
      zero += 1

print(positive)
print(negative)
print(zero)

#problem 13: multiply all elements in list together
num = [1 , 2, 3 ,4 ,5]
product = 1

for i in num:
    product= product * i
   
print(product)

#problem 14: find the index of a given element without using index
num = [10, 20, 30, 40, 50]
target = 30

for i in range(len(num)):
   if num[i] == target:
      print("the position it is at:", i)

#problem 15:swap first and the last element
num = [10, 20, 30, 40, 50]

first = num.pop(0)
last = num.pop(-1)
num.insert(0, last)
print(num)

num.append(first)
print(num)

#problem 16: check if the list reads same forwaard and backward

num = [1, 2, 3, 2, 1]
reverse = [ ]

if num == num[::-1]:
   print("panlindrome")

else:
   print("not a palindrome")

#problem 17: print list in pair
num = [1, 2, 3, 4]

for i in range(len(num) -1):
   print((num[i], num[i+1])) 
   
#problem 18: 