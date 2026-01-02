#MINI PROJECT 1 :STUDENT marks manager:

# marks = []

# #step 1: input 5 marks
# for i in range(5):
#   m = int(input("Enter your marks? "))
#   marks.append(m)

# #step 2: display stat
# print("Highest Marks: ", max(marks))
# print("Lowest Marks: ",min(marks))
# print("Average : ", sum(marks)/len(marks))

# #step 3: convert to tuple
# tuple_marks = tuple(marks)
# print("Mark as tuple: ", tuple_marks)

# #step 4: convert to set
# set_mark = set(marks)
# print("Marks as Set: ", set_mark)

# #step 5: show how many unique marks are there:
# print("Numbers of unique marks: ", len(set_mark))

#problem 1: count vowels aand consonants:
# word = input("Enter a word: ").lower()
# vowels = ["a", "i", "e", "o", "u"]
# count_vowels = 0
# count_consonant = 0

# for i in word:       #check each word till it end
#    if i.isalpha():        #only when its alphabets
#       if i in vowels:
#          count_vowels += 1           #add 1 in counts when u find vowels in input
#          ("Number of vowels : ", count_vowels)

#       else:
#          count_consonant += 1

# print("Number of vowels : ", count_vowels)
# print("Number of consonant : ", count_consonant)

# problem 2 : use loop to reverse manually

# word = "hriddan"
# new_word = " "

# for i in word:
#    new_word = i + new_word     #new_word = h , new_word = r + h,  new_word = i +hr
                                 

# print(new_word)
   
#problem 3: find palindrome sequence

# word = "Nurses run"
# new_word = word.replace(" ", "").lower()
# print(new_word)

# palindrome_word = " "

# for i in new_word:
#     palindrome_word = i + palindrome_word

# if new_word == palindrome_word:
#     print("True")

# else :
#     print("False")

#problem 4: count how many times each character occured:
# word = input("Enter a word : ")
# counting_characters = {}   #empty dictionary

# for i in word:
#    value = word.count(i)      #count how many times charcter occured and storing it in value
#    counting_characters[i] = value    #appendig that to dictionary

# print(counting_characters)

#problem 5: count words in sentence

# sentence = input("Enter a sentence: ")
# words = sentence.split()

# print(words)
# print("No. of words in this sentence is : ", len(words))

#problem 6: remove all the white spaces 

# word = input("write something here: ")
# formatted_name = word.replace(" ", "").strip()
# print(formatted_name)

#problem 7: remove all the digits from the string

s = "hello245n456ik3i"
result = " "

for i in s:
    if not i.isdigit():
        result += i

print(result)

s = "he22lo557s3hruti"
num = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9'] #u are checking string number not int number 
result = " "

for i in s:
    if i not in num :
       result += i

print(result)

#problem 8:  replace vowel with star
word = "beautiful"
vowel = ['a' ,'i', 'e', 'o', 'u']

for ch in word:
    if ch in vowel:
        word = word.replace(ch, "*")   #here word and word.replace the variable with which u store the
#replced string and the variable with which u replaced must be same.

print(word)

#problem 9: find the longest word in the sentence

# sentence = "Python is amazing"

# for word in sentence:
#     print(len(word))   
#wrong method cuz it consider the sentence as whole not word by word so one character length is checkec
#and so use split to separate word in separte items to find lenth


sentence = "Python is amazing"
words = sentence.split()

longest_word = max(words, key = len)    #max(list, key = default alphabeticaally)
                                        #max(list, key = len) cuz we want max length
print("Longest word :", longest_word)

#problem 10: find no. of uppercase, lowercase, digits and symbol.
#whenever their is find use count method making an empty variable and then storing value

word = "Hello123!"
count_uppercase = 0
count_lowercase = 0
count_digit = 0
count_symbol = 0

for i in word:
    if i.isupper():
        count_uppercase += 1

    elif i.islower():
        count_lowercase += 1

    elif i.isdigit():
        count_digit +=1

    else:
        count_symbol +=1

print("Digit :", count_digit)
print("Uppercase :", count_uppercase)
print("Lowercase :", count_lowercase)
print("Symbol :", count_symbol)

#problem 11: remove duplicate charcter from a string
word ="aabbccddee"
result = " "

for i in word:
    if i not in result:
        result += i

print(result)

#problem 12: find a non-repeating character

word = "swiss"
result ={ }

for i in word:
    value = word.count(i)
    result[i] = value #find if a character has been repated and how much it has been repeated

print(result)

ressult = sorted(result.items(), key = lambda x : x[1]) #sort using ascending order to get 1
print(ressult[0])

#problem 13: check if two strings are anagram:

sentence = "listen silent"
words = sentence.split(" ")

#swap two words
result = words[1] + " " + words[0]
print(result)

#problem 14 : convert first letter of every word in uppercase without using .title

sentence = input("Write a sentence here: ")
words = sentence.split()     #split into list of words

for w in words: 
    first = w[0].upper()    #first letter of that word is capitalised
    rest = w[1:]            # keep remaining letters same
    result = result + first + rest + " "

print(result)

# problem 15: reverse each word individually but keep sentence order
sentence = "I love python"
words = sentence.split()
result = " "  #to store all reverse word

for w in words:  # take one word from list
    temp = " "     #reverse one word at a time
    for i in w:  #it takes one chatacer at a time
        temp = i + temp
    result += temp + " "
 
print(result)