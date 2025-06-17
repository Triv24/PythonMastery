# Strings in Python :

- Strings are sequences of characters. They can be enclosed in single quotes or double quotes.
- Strings are immutable, meaning they cannot be changed after they are created.
- Strings can be concatenated using the + operator.
- Strings can be repeated using the * operator.
- Strings can be indexed and sliced like lists.
- Strings have several built-in methods, such as len(), lower(), upper(), and split().
- Strings can be formatted using the % operator or the str.format() method.
- Strings can be used in conditional statements and loops.

- Example :
```py
x = "Hello"
a = """
H
E
L
L
O
"""

s = '''
hello
world
'''
b = 'hi'

```

## String Slicing in Python :

- String slicing is a way to extract a subset of characters from a string.
- It is done using square brackets `[]` and the syntax is `string[start:stop:step]`.
- The start index is inclusive
- the stop index is exclusive
- the step(Optional) is the increment between indices.

- Example :
```py
a = "Hello World"
c = a[2:6]
print(c)  # Outputs: llo
d = a[:5]
print(d)  # Outputs: Hello
e = a[1::2]
print(e)  # Outputs: elloWrd
```

## Modifying Strings :
- Strings are immutable, so you cannot change a string after it is created.
- However, you can create a new string by concatenating or slicing the original string.
- You can also use the `replace()` method to replace a substring with another substring.
- You can use the `split()` method to split a string into a list of substrings.
- You can use the `join()` method to join a list of strings into a single string.

- Example :
```py
a = "Hello World"
b = a.replace("World", "Universe")
print(b)  # Outputs: Hello Universe
```

## String Methods :
1. `lower()`: Converts all uppercase characters in the string to lowercase.
2. `upper()`: Converts all lowercase characters in the string to uppercase.
3. `title()`: Converts the first character of each word to uppercase and the rest to lowercase.
4. `strip()`: Removes leading and trailing whitespace from the string.
5. `split()`: Splits the string into a list of substrings based on a specified separator
6. `join()`: Joins a list of strings into a single string.
7. `replace()`: Replaces a specified substring with another substring.
8. `find()`: Returns the index of the first occurrence of a specified substring.
9. `count()`: Returns the number of occurrences of a specified substring.
10. `startswith()`: Returns True if the string starts with a specified substring, False otherwise.
11. `endswith()`: Returns True if the string ends with a specified substring, False otherwise

```py
b = "     My name is Triveni"
a = b.strip()
print(a.lower())  # Outputs: my name is triveni
print(a.upper())  # Outputs: MY NAME IS TRIVENI
print(a.replace("name", "Name")) # My Name is Triveni

```

## Concatenating Strings in Python :

- We use the `+` operator to concatenate multiple strings.

- Example :
```py
a = "string1"
b = "string2"
c = a + " " + b
print(c)  # Outputs: "string1 string2"
```

## Formatting Strings in python:
- We use the `format()` method to format strings.
- We can use the `f` string notation to format strings.
- We can use the `str.format()` method to format strings.

- Example 

```py
a = "Hello, {}!".format("World")
print(a)  # Outputs: Hello, World!

text = "I am {} and I have {} pens"
age = 25
pencount = 12
print(text.format(age, pencount))  # Outputs: I am 25 and I have 12 pens

# Using f-string notation as :

text = f"i am {age} and I have {pencount} pens"
print(text)  # Outputs: i am 25 and I have 12 pens
```