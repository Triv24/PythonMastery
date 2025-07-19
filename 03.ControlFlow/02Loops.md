# Loops in Python :

## While Loop :
- The while loop in Python is used to execute a block of code as long as the test expression(condition) is true.

```py
int i = 6
while i>0 :
    print(i)
    i--
```


## For Loop :

- For loop Normal :
```py
for i in range(0,5) :
    print(f"Count is {i}")
```

- For Loop for iterating trhough LISTs :
```py
lists = ['a', 'b', 'c']

for ele in lists :
    print(ele)
```

## `else` Statement for Loops :

- for loops have an else statement block, which only executes if the for loop is not broken via `break` statement until its executed completely.

- example :
```py
for num in range(1, 101):
    for i in range(2, num):
        if num%i==0:
            break
    else:
        print(num)
```

- This program prints all the prime numbers from 1-100.
- the else statement only executes if the for loop is not broken via `break` statement.