#problem 1: create a class with brand and a model and print the details
class Car:
    def __init__(self, brand, model):
      self.brand = brand
      self.model = model

    def __str__(self):
        return f"The name of the car is {self.brand} of model number {self.model}"

car1 = Car("BMW", "21")
print(car1)

#problem 2: make a class of sudent with name and marks and method to display marks
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __str__(self):
        return f"{self.name} has obtained {self.marks}."
    
    def show_marks(self):
        return self.marks
    
s = Student("Shruti", 96)
print(s)
s.show_marks()

#problem 3:class of rectangle with length and width and calculate area
class Rectangle:
    def __init__(self, lenght, width):
        self.lenght = lenght
        self.width = width

    def area(self):
        return self.lenght * self.width

r = Rectangle(5, 8)
print(r.area())
        
#problem 4: class bankaccount with name and balance and method to deposit money
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit_money(self, amount):
        self.balance += amount
        print(f"{amount} deposited successfully!!, New balance is {self.balance}")
    
acc = BankAccount("Shruti", 1000)
print(acc.deposit_money(500))

#problem 5: class employee and add method to increase salary by 10% 
class Employee:
    def __init__(self, name, salary):
        self.name= name
        self.salary = salary

    def increment(self, hike):
        self.salary = self.salary + (self.salary * hike)
        print(f"Congratulations, you got {hike*100}% hike in your salary. Now the total salary u get is {self.salary}")

e = Employee("Ram", 500)
print(e.increment(0.10))

#problem 6: class book with title and author and method to print title by author
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} is writen by the famous {self.author}."
    
book = Book("The nitangle", "Shruti Doshi")
print(book)

#problem 7: class  temp convert temp c to f
class Temperature:
    def __init__(self, celcius):
        self.celcius = celcius

    def convert(self):
        return (self.celcius * 1.8) + 32
    
temp = Temperature(32)
print(temp.convert())

#problem 8: class counter which increases the count each time the method is counnted
class Counter:
    def __init__(self, count):
        self.count = count

    def increase(self):
        self.count += 1
        return (self.count)

c = Counter(0)
print(c.increase())
print(c.increase())

#problem 9: class circle method to calculate circumference
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def circumference(self):
        return 2 * 3.14 * self.radius
    
circle = Circle(2)
print(circle.circumference())

#problem 10: Parent class animal , child class dog n cat with their own sound
class Animal:
    def __init__(self):
       pass

    def sound(self):
        print("Animal makes alot of sound.")

class Dog(Animal):
    def sound(self):
      print("Dog sounds wooh-wooh.")

class Cat(Animal):
    def sound(self):
      print("Cat says meow.")

animal = Animal()
print(animal.sound())
dog = Dog()
print(dog.sound())
cat = Cat()
print(cat.sound())

#problem 11: parent class vehicle and child class bike use method overriding
class Vehicle:
    def __init__(self):
        pass

    def start(self):
        print("To start a car u need to step on accelorator.")

class Bike(Vehicle):
    def __init__(self):
        pass

    def start(self):
       print("Bike starts with a kick.")

v = Vehicle()
v.start()
b = Bike()
b.start()

#problem 12: class person with private age get and set age  
class Person:
    def __init__(self):
        self.__age = 25

    @property
    def age(self):
        return self.__age
    
    @age.setter   
    def age(self, value):
        self.__age = value
        
       

p = Person()
print(p.age)
p.age = 30
print(p.age)

#problem 13: class bankacoount prevent negative balance using encapsulation
class BankAccount:
    def __init__(self):
        self.__balance = 1000

    @property
    def balance(self):
        return self.__balance
    
    @balance.setter
    def balance(self, amount):
        if amount < 0:
            print("Balance cant be negative.")

        else:
            self.__balance = amount  
        
acc = BankAccount
print(acc.balance)
acc.balance = 500
print(acc.balance)

#problem 14: class shape , subclass square and triangle and implement area
class Shape:
    def __init__(self):
        pass
    
class Square(Shape):

    def __init__(self, length):
        self.length = length

    def area(self):
        return self.length*2

class Triangle(Shape):
    def __init__(self, height, base):
        self.height = height
        self.base = base

    def area(self):
        return 1/2 * self.base * self.height

square = Square(2)
print(square.area()) 
triangle = Triangle(2, 3)
print(triangle.area())   

#problem 15: class student with class variable and change for one object
class Student:
    school_name = "Sinhgad public school"

    def __init__(self, name):
        self.name = name

s1 = Student("Shruti")
s2 = Student("Riya")
s1.school_name = "English medium school"
print(s1.school_name)
print(s2.school_name)

#problem 16: class Calculator use static method to add two number
class Calculator:
    def __init__(self):
        pass

    @staticmethod
    def add(a,b):
        return a+b
    
calc = Calculator
print(calc.add(5,4))

#problem 17: class product where use @property to make price not negative  
class Product:
    def __init__(self, price):
        self._price = price
    
    @property
    def price(self):
        return self._price
    
    @price.setter
    def price(self, value):
        if value < 0 :
            print("Price cant be negative.")

        else:
           self._price = value

prod = Product(500)
print(prod.price)
prod.price = -200
print(prod.price)
prod.price = 800
print(prod.price)

#problem 18: class employee that keeps track of total employee created 
class Employee:
    count = 0
    def __init__(self):
        Employee.count += 1

    def show_count(self):
        return Employee.count
    
e1 = Employee()
e2 = Employee()
print(e1.show_count())

#problem 19: operator overloading that add two points in class point
class Point:
    def __init__(self, point):
        self.point = point

    def __add__(self, other):
        return Point(self.point + other.point)
    
p1 = Point(5)
p2 = Point(7)
p3 = p1 + p2
print(p3)
    
#problem 20: class movie use str to print movie name nicely
class Movie:
    def __init__(self, name , director):
        self.name = name
        self.director = director

    def __str__(self):
        return f"{self.name} is made by incredibly talented {self.director}."
    
m = Movie("Hum Saath Saath Hain", "Sooraj Barjatya")
print(m)

#problem 21: abstarct class payment amethhod payment, subclass upi, card
from abc import ABC, abstractmethod

class Payment(ABC):

   @abstractmethod
   def payment(self):
       pass

class UPI(Payment):
    
    def payment(self):
        print("For UPI payment u just need to scan QR code for hassle free money tranfer")

class Card(Payment):
    
    def payment(self):
        print("For card payment u need to tap the card and add your pin to tranfer money")

upi = UPI()
upi.payment()

c1 = Card()
c1.payment()

#problem 22: class car , sub class engine call engine.start()
class Car:
    def __init__(self):
        pass

class Engine(Car):

    def start(self):
        print("To start the engine of car press the power button.")

e = Engine()   
e.start()      