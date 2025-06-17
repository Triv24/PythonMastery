# Lists in Python :

- A list is a collection of items that can be of any data type, including strings, integers
- Lists are denoted by square brackets `[]` and elements are separated by commas `,`
- Lists are ordered, meaning that the order of elements matters
- Lists are mutable, meaning that they can be modified after creation
- Lists can be nested, meaning that they can contain other lists as elements
- Lists can be sliced, meaning that they can be subsetted to extract a portion of the list
- Lists can be concatenated, meaning that they can be combined with other lists
- Lists can be indexed, meaning that they can be accessed by their position in the list
- Lists can be iterated over, meaning that they can be looped over in a for loop
- Lists can be sorted, meaning that they can be rearranged in a specific order
- Lists can be reversed, meaning that they can be rearranged in reverse order


- Example :
```py
thisList = ['apple', 'app', 'a']
print(thisList)

c = len(thisList)
print(c)
```

## List Methods in Python :
- `append()`: Adds an element to the end of the list.
- `extend()`: Adds multiple elements to the end of the list.
- `insert()`: Inserts an element at a specified position in the list.
- `remove()`: Removes the first occurrence of an element in the list.
- `pop()`: Removes and returns an element at a specified position in the list.
- `index()`: Returns the position of the first occurrence of an element in the list.
- `count()`: Returns the number of occurrences of an element in the list.
- `sort()`: Sorts the list in-place.
- `reverse()`: Reverses the list in-place.
- `copy()`: Returns a copy of the list.
- `clear()`: Removes all elements from the list.
- `sort()`: Sorts the list in ascending order.
- `reverse()`: Reverses the list in-place.
- `append()` : Appends an element at the last.

- Example :

```py
thisList = ['apple', 'app', 'a']
print(thisList)

thisList.append('b')
print(thisList)
```