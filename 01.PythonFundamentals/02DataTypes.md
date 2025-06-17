# Data Types in Python :

- 1. Text type : `str`
- 2. Number type : `int` , `float`, `complex`
- 3. Sequence type : `list`, `tuple`, `Range`
- 4. Mapping type : `dict`
- 5. Set type : `set`, `frozenset`
- 6. Boolean type : `bool`
- 7. Binary type : `bytes`, `bytearray`, `memoryview`
- 8. None type : `NoneType`

```py
_string = "Hello World"

_String2 = """
Hello
World
!
!
"""

_Integer = 123
_Float = 3.14
complex d = 1j
_List = ['apple', 2, 'banana' ]
_Tuple = ('apple', 2, 'banana')
_Range = range(4)
_Dict = {"name" : "Triveni", "Age" : 24}
_Sets = {1,2,3,4}
_FrozenSets = frozenset({ 'apple', 'cherry' })
_Bool = True
_Byte = b"hi"
_ByteArray = bytearray(5)
_MemoryView = memoryview()
bytes(6)
```

## The `type()` method in Python :

- Returns the DATA-Type of the argument passed in it.
- Example :
```py
x = False
print(type(x))

y = b"hi"
print(type(y))

z = 34.2
print(type(z))

```

