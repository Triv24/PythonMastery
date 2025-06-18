# Reading and Writing Files in Python :
1. Reading a text file
2. Reading a CSV file
3. Reading an Excel file
4. Reading a JSON file
5. Reading a binary file
6. Reading a zip file
7. Reading a PDF file
8. Reading a Word document file
9. Reading a PowerPoint file
10. Reading a presentation file
11. Reading a image file
12. Reading a audio file
13. Reading a video file
14. Reading a HTML file

```py
# Reading a file :
with open('fileName.txt', 'r') as file:
    data = file.read()
    print(data)

#Writing a File :
with open('fileName.txt', 'w') as file :
    file.write('Hello, World!')
    # This replaces the existing text in the file.
    # If u want to retain the existing data in file, and simply add the content, you can use `append` mode while opening a file.

# Appending into a file :
with open('fileName.txt', 'a') as file :
    file.write('Hello, World!')

# Reading Lines from Text Files :
with open('fileName.txt','r') as file :
    content = file.readlines()
    for line in content :
        print(line.strip())
```

## Handling FileNotFound Error in Python :
- If you are trying to open a file that does not exist, Python will raise a FileNotFoundError. 
- You can handle this error using a try-except block.

```py
file_path = "fileName.txt"

try:
    with open(file_path, 'r') as file:
        data = file.read()
        print(data)
    except FileNotFoundError:
        print(f"The file {file_path} does not exist.")

```



