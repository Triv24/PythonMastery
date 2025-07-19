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

## slicing in Lists :

```py
list1 = [1, 2, 3,4, 5, 6,7]

print(list1[1:5])
print(list1[3:])
print(list1[:5])

print(list1[::2]) # prints every 2nd element (Iterates over all the elements and starting from first element, prints every 2nd element)

print(list1[::-1]) # prints the list in reverse order with every 1st element i.e. all elements
print(list1[::-2]) # prints the list in reverse order with every 2nd element
```

## Printing the values & index of list in 1 iteration :
- It can be done by using `enumerate()` function in python.

```py
list1 = [1, 2, 3, 4, 5, 6, 7]

for index, nums in enumerate(list1) :
    print(f"Index: {index}, Value: {nums}")
```

## List Comprehension :

- whatever we want to do in a list, we can do that in the list itself :

- It is a more compact way of creating lists.
- It is faster than using for loops to create lists.

- Example :

`list1 = [x**2 for x in range(0,6)]`

`even_nums = [num for num in range(10) if num%2==0]`

```py
list1 = [1, 2, 3, 4]
list2 = ['a', 'b', 'c', 'd' ]

pair_list = [[i,j] for i in list1 for j in list2 if i==j]
print(pair_list)
```

### List comprehension with function calls :
- We can use function calls inside list comprehension.

- For Example :

```py
words = ['hello', 'world', 'python', 'programming']
lengths = [len(word) for word in words]
```