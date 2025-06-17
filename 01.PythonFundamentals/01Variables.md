# Variables in Python :

```py
x = 15
print(x)
# Output : 15
```
## Variable Naming Conventions :
- In Python, variable names are case sensitive and can contain :
    - letters (a-z, A-Z), 
    - digits(0-9) 
    - underscores (_).

- They must start with a letter/underscore and 'cannot contain spaces'. 
- It's a good practice to use meaningful variable names to make your code more readable.


# Comments in Python :

### Single Line Comments :
- We use a `#` before the single line comment.

- Example :
```py
# This is a single line comment
# This is a single line comment2
```
### Multi Line Comments :
- We use triple quotes `""" """` or `''' '''` to write multi line comments.

- Example :
```py
"""
This is a multi line comment
This is a multi line comment
"""
```
### Docstrings :
- We use triple quotes `""" """` or `''' '''` to write docstrings.
- Docstrings are used to describe the function or class.

- Example :
```py
def add(a, b):
    """
    This function adds two numbers
    Args:
    a (int): The first number
    b (int): The second number
    Returns:
    int: The sum of a and b
    """
    return a + b
```
