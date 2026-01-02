#problem 1: program that display cwd of ur system(loction of folder in which ur working)
import os

print("Current working directory is:\n", os.getcwd())

# #problem 2:change cwd to folder name data and print new directory
import os

if not os.path.exists("data"):
    os.mkdir("data")

os.chdir("data")
print(os.getcwd())

#problem 3: list all the files and folder in given directory path
import os

items = os.listdir(".")
for item in items:
    print(item)

#problem 4: create multiple folders at once
import os

print(os.makedirs("new/directory/created", exist_ok= True))

#problem 5: remove a directory
import os

if os.path.exists("data"):
   os.rmdir("data")
else:
   print("folder not found")

# #problem 6: remove multiple directory
import os

os.removedirs("new/directory/created")

# problem 7: rename a file
import os

os.rename("10 problems on regex.py", "10 problems of regex.py")

#problem 8: check if file or folder or not exist
import os

path = "10 problems of api.py"

if os.path.isfile(path):
   print("It is a file")
elif os.path.isdir(path):
   print("Its a folder")
else:
   print("File not found")