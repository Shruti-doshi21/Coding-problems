#problem 1: check if text contains python 
import re

text = "I love python programming"
pattern = r"python"

if re.search(pattern, text):
    print("Match found")
else:
    print("Mtach not found")

#problem 2: find all digit in string
import re

text = "My phone is 9374857459"
pattern = r"\d+"

if re.findall(pattern, text):
    print("Match found")
else: 
    print("Match not found")

#problem 3: extract only lowercase letters
import re

text = "PyThOn123"
pattern = r"[a-z]+"

if re.findall(pattern, text):
    print("Match found")
else: 
    print("Match not found")

#problem 4: validate gmail as it must contain @, .com     #write
import re

text = "test123@gamil.com"
pattern = r"^[a-zA-Z0-9._]+@[A-Za-z]+\.(com)$"
pattern = r"[a-z][0-9]@[a-z].com"

if re.search(pattern, text):
    print("Email is correct")
else:
    print("Incorrect email")

#problem 5: validate an indian phone no. sarting with 6,7,8,9
import re

text = "9847362830"
pattern = r"^[6-9]\d{9}+"

if re.findall(pattern, text):
    print("Phone no. is correct")
else:
    print("Incorrect number")

#problem 6: match a word at the begining
import re

text = "Hello world"
pattern = r"^Hello"

if re.search(pattern, text):
    print("Sentence starts with hello")
else:
    print("Doesnt starts with hello")

#problem 7: match the end of text
import re

text = "Good bye"
pattern = r"bye$"

if re.search(pattern, text):
    print("Sentence ends with bye")
else:
    print("Doesnt ends with bye")

#problem 8:extract date from text
import re

text = "My DOB is 12-06-2000"
pattern = r"\d{2}-\d{2}-\d{4}"

date = re.findall(pattern, text)
print(date)

#problem 9:find consecutive repeating characters  #write
import re

text = "aabbccddeee"
pattern = r"(.)\1+"

match = re.findall(pattern, text)
print(match)

#probelm 10: password validation 8 character, 1 uppercase, 1 digit  #write
import re

text = " Test1234"
pattern = r"[a-z][A-Z][0-9]{8}"

match = re.search(pattern, text)
print(match)