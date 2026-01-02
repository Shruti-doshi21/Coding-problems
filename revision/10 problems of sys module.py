#problem 1: print all the command line argumentes passed
import sys
print("Command line argument:\n", sys.argv )

#problem 2: print current python version using sys
import sys
print("Current python version is :\n", sys.version)

#problem 3: print the operating system type
import sys
print("Operating system type:\n",sys.platform )


#problem 4: program that print list of directory where python goes to search for module
import sys

for path in sys.path:
    print(path)

#problem 5: print maximum size an integer can have in python
import sys
print("Max size in python:\n", sys.maxsize)

#problem 6: print a memory size of an object
import sys
print(sys.getsizeof(10))
print(sys.getsizeof("hello"))

#problem 7: print all the modules u have intsalled in python
import sys

print("The modules in have:\n", sys.modules)

#problem 8: print how many time a function can recursive itself
import sys
print("The recusrsion limit is :\n", sys.getrecursionlimit())
