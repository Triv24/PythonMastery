# Classes in Python :
- here's a detailed overview of how we can efficiently use classes in python:
- Classes are a way to encapsulate data and methods that operate on that data. They are essentially blueprints or templates that define the properties and behavior of an object.
- We can define a class using the `class` keyword followed by the name of the class and a colon (`:`). 
- For example: `class Car:`

- Inside the class definition, we can define attributes (data) using the `self` keyword, which is a reference to the instance of the class and is used to access variables and methods from the class. 
- For example: `self.color = "red"`.
- We can also define methods inside the class definition, which are functions that belong to the class and operate on the attributes of the class.
- For example: `def move(self): print("The car is moving")`.
- the `self` keyword is compulsory in function arguments when defining methods inside a class in Python
- We can create an instance of a class by calling the class name followed by parentheses `()` and passing in any required arguments. For example: `my_car = Car()`.

- We can access the attributes and methods of a class instance using dot notation. 
- For example:
- `my_car.color` to access the `color` attribute
- `my_car.move()` to call the `move` method

- Classes in Python are a powerful tool for organizing and structuring code, and are a fundamental concept in object-oriented programming.

# Objects in Python :
- An object in Python is an instance of a class. It has its own set of attributes (data) and methods (functions) that can be used to manipulate the data.
- Objects are created by calling the class name followed by parentheses `()` and passing in any required arguments
- Objects can be thought of as a container that holds data and functions that operate on that data
- Objects can be used to represent real-world entities such as cars, people, and buildings
- Objects can be used to represent abstract concepts such as numbers, strings, and lists
- Objects can be used to represent complex systems such as banking systems, inventory systems, and social networks

- for example :
```py
class Car:
    def __init__(self, color, model):
        self.color = color
        self.model = model

    def display(self):
        print(f"{self.color} {self.model}")

my_car = Car("red", "Toyota") # creating an object of the Car class
my_car.display() # calling the display method on the object

```

