#problem 1: take two numbers and print the quotient
# try: 
#     a = int(input("Enter a number: "))
#     b = int(input("Enter a number: "))

#     result = (a / b)

# except (ValueError, TypeError):
#     print("You have given an invalid input")

# except ZeroDivisionError:
#     print("You cannot divide by zero")

# else:
#     print(result)

#problem 2: convert a string into integer
# try:
#     num = int(input("Enter a number: "))

# except ValueError as e:
#     print("Error: ", e)

#problem 3: try to print an element from the list index given by the user
# try:
#     num = [1, 2, 4, 5]
#     a = int(input("Enter the index: "))
#     element = num[a]

# except IndexError as e:
#     print("Error: ", e)
# except ValueError as e:
#     print("Error: ", e)

# else:
#     print(f"The value at index {a} is {element}.")

#problem 4: file not found error
# try: 
#   with open("demo.txt", "r")as f:
#     print(f.read())

# except FileNotFoundError as e:
#     print("Error: ", e)

# #problem 5: multiple except error by taking 2 num and dividing it
# try: 
#    a =  a = int(input("Enter a number: "))
#    b = int(input("Enter a number: "))

#    result = (a / b)

# except (ValueError, TypeError):
#    print("Wrong input value.")

# except ZeroDivisionError as e:
#    print("Error: ", e)
   
# else: 
#    print(result)
#    print("Success")

#problem 6: use try and finally, write program ended in finally
# try:
#     a = int(input("Enter a value: "))

# except ValueError:
#     print("Wrong input value.")

# finally:
#     print("Program ended!!")

#problem 7: ask user for a key and print its value from dictionary
# try: 
#     d = {"name": "shruti", "age": 21}
#     k = input("Enter a key: ")
#     print(d[k])

# except KeyError:
#     print("The key doesnt exist.")

#problem 8: take input as age and then raise a value error if not between 0 or 120
# age = int(input("Enter your age: "))

# if 0 < age > 120 :
#     raise ValueError ("Enter appropriate error.")

# else:
#     print("U entered your age correctly!!")

#problem 9: take a balance and withdrawal amount  and raise an error if withrawal is greater
# try :
#     balance = int(input("Enter your balance: "))
#     amount = int(input("Enter your withrawal amount: "))

#     if amount > balance:
#         raise ValueError("Withrawal amount cant be greater than balance.")
    
#     else:
#         print(balance - amount)
    
# except ValueError as e:
#     print("Error:", e)

#problem 10: create a custom excepton class and raise it if passward is < 6  
#     pass

# try : 
#    password = input("Enter a pasword: ")

#    if len(password) < 6:
#     raise InvalidPasswordError ("Password must be greater than 6 characters!!")
   
# except InvalidPasswordError as e:
#    print(e)

# else:
#     print("You entered correct password.")

#problem 11:  write a safe_div function that return error 
# def safe_div():
#    try:
#     a = int(input("Enter a number: "))
#     b = int(input("Enter a number: "))
#     result = a/b
   
#    except (ValueError, ZeroDivisionError):
#       print("Invalid input.")

#    else:
#       print(result)
#       print("We have achieved safe division.")

#    finally:
#       print("Program is complete")

# safe_div()

#problem 12: 
# try: 
#   a = float(input("Enter a number: "))
#   b = float(input("Enter a number: "))
#   op = input("enter operator(+,-,*,/): ")

#   if op not in ['+', '-', '*', '/']:
#      raise ValueError("Invalid operator.")
  
#   if op == '+':
#     result = (a+b)

#   elif op == '-':
#     result = (a-b)

#   elif op == '*':
#     result = (a*b)

#   elif op == '/':
#     result = (a/b)

# except ValueError as e:
#   print(e)

# except ZeroDivisionError as e:
#   print(e)

# else:
#   print("Result:",result)

# finally: 
#   print("Calculation is complete!!")