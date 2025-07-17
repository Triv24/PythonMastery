# Debugging in Python :

## Debugging using `print` Statement :

- Example :
```py
def complex_calc (a, b):
    intermediate_result = a*2
    print(f"Intermediate result is : {intermediate_result}")

    final_result = intermediate_result + b
    print(f"Final result is : {final_result}")

    return final_result
```

- Debugging in python in one way can be done by using the `print` statement.

## Debugging using Logging :

- A logging module in python provide a flexible way to log message from ur code. It happens in different LOG LEVELS.

- `logging` is a module in python that needs to be imported.

- Example :

```py
import logging

# Different levels of logging :
logging.basicConfig(level=logging.DEBUG)
logging.debug("This is DEBUG message")
logging.info("This is INFO message")
logging.warning("This is WARNING message")
logging.error("This is ERROR message")
logging.critical("This is CRITICAL message")
```

## Format Logging in Python :

- Example :

```py
import logging

logging.basicConfig(format='%(asctime)s - %(levelname)s - %(message)s', lev=logging.DEBUG)

logging.debug("this is a debug message")
```

## Log into a FILE :

- Example :

```py
import logging

logging.basicConfig(filename='example.log', format='%(asctime)s - %(levelname)s - %(message)s', level=logging.DEBUG)

logging.debug("This is the Debug Message along with time written to a file named example.log")
```

- for every run, the data gets appended to the file instead of overwriting.

- When you write a program, it is significant to maintain a logging file, so that if a hacker tries to do something, the log data stores the activity.

- Although sometimes, a hacker can also delete the log data.

# Creating a Handler for logging :

- Example :

```py
import logging 

logging.basicConfig(filename='example.log', format='%(asctime)s - %(levelname)s - %(message)s', level=logging.DEBUG)

file_handler = logging.FileHandler('example3.log')
file_handler.setLevel(level=logging.DEBUG, handlers=[file_handler])

logging.debug("this is a debug message")

```

# Logging with different Loggers :

- Example :

```py
import logging

logger = logging.getLogger('my_logger')
logger.setlevel(logging.DEBUG)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
logger.addHandler(console_handler)

logger.debug("This is a debug message")
logger.info("This is the info message")

```

# Logging with Filters in Python :

- Example :

```py 
import logging

class CustomFilter(logging.Filter):
    def filter(self, record):
        return 'important' in record.getMessage()

logger = logging.getLogger('filtered_logger')

```