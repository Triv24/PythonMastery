# Reading and Writing CSV Files in Python :

- CSV stands for `Comma Separated Values`

```py
import csv

data = {
    ['name', 'age', 'city'],
    ['Alice','25','NewYork']
}

#Writing in a CSV File :
with open('file.csv', 'w', newline='') as csv_file :
    csv_writer = csv.writer(csv_file)
    csv_writer.writerows(data)

#Reading in CSV File :
with open('file.csv', 'r', newline=''):
    csv_reader = csv.reader(csv_file)
    for row in csv_reader :
        print(row)
```

# Read and Write Excel File :

- We need to install a library called : `openpyxl`.
- You can install it by running `pip install openpyxl` in your terminal.
- Here is how you can read and write an Excel file using Python :

```py
import openpyxl

workbook = openpyxl.Workbook()
sheet = workbook.active

data = {
    ['name', 'age', 'city'],
    ['Alice','25','NewYork']
}

# Writing in Excel File :
for row in data :
    sheet.append(row)

workbook.save("filename.xlsx")

# Reading in Excel File :
loaded_workbook = openpyxl.load_workbook("file.xlsx")
loaded_sheet = loaded_workbook.active

for row in loaded_sheet.iter_rows(values_only=True) :
    print(row)
```
