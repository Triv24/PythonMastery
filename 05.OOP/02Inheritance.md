# Inheritance in Python :
- Here's a detailed review on Inheritance in python :
- Inheritance is a mechanism in object-oriented programming (OOP) that allows one class to inherit properties, methods, and behavior from another class. The class that is being inherited from is called the parent or superclass, and the class that is doing the inheriting is called the child or subclass.

- Example :
```py
class Animal:
    def __init__(self, name):
        self.name = name
        def eat(self):
            print(f"{self.name} is eating")

class Dog(Animal):
    def bark(self):
        print(f"{self.name} is barking")

# Animal -> Parent class [super class]
# Dog -> Child class [sub class]
```

### The `super()` in Python Inheritance :

- The `super()` function in Python is a built-in function that allows you to access the methods and properties of a parent class from a child class. 
- It returns a proxy object that allows you to access the methods and properties of the parent class.
- Proxy object means :
- It does not create a new object, but it allows you to access the methods and properties






