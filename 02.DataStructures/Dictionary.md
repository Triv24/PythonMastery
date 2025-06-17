# Dictionaries in Python :
- A dictionary is a collection of key-value pairs. 
- It is an unordered collection of items, where each item is a pair of a key and a value.
- Dictionaries are mutable, meaning they can be modified after creation.
- Dictionaries are defined by placing a series of key-value pairs within curly brackets {}.
- Each key is unique and maps to a specific value.

- Example :
```py
people = {"name" : "Triveni", "age" : 25}
print(people)
print(people.keys())
print(people.values())

print(people["name"])
```

# Dictionary Methods in Python :
- The `keys()` method returns a view object that displays a list of all the available keys in the dictionary.
- The `values()` method returns a view object that displays a list of all the available values in the dictionary.
- The `items()` method returns a view object that displays a list of a tuple of a key
value pair in the dictionary.
- The `get()` method returns the value for a given key if it exists in the dictionary.

### Iterating through a dictionary :

```py
people = {"name" : "Triveni", "age" : 20, "Contact" : 95525}

for key in people :
    print(key)
    print(people[key])

for key in people.keys():
    print(key)

for val in people.values():
    print(val)
```
