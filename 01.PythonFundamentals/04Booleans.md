# Evaluating Booleans in Python :

for : 
```py
a = bool('abc')
b = bool(123)
c = bool([1,2,3, "apple"])

print (a,b,c) # output : True True True
```

- Everything here is returned as True. 
- But for certain conditions, it returns False :
    - Empty List
    - Empty Tuple
    - Empty Dictionary
    - Zero
    - Empty String
    - None

for : 
```py
a = bool([])
b = bool(())
c = bool({})
d = bool(0)
e = bool('')
f = bool(None)

print(a,b,c,d,e,f)

# Output : False False False False False False
```

