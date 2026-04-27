import csv

file_path = 'data/country.csv'

# 1. Skip the header record and print rest of the records 
with open(file_path,encoding='UTF8') as f:
    csv_reader = csv.reader(f,delimiter=',')
       
    # next() function skips current line and goes to the next line
    next(csv_reader)

    # # Basic printing of all rows
    for line in csv_reader:
        # print(line[0][0:3]) # to display first 3 char of first item of the list
        print(line)

# 2. Another way to access/skip the header record using enumerate class
    # Access the index number/get access to the header 
    # For each row , get the row number and row data
with open(file_path,encoding='UTF8') as f:
    csv_reader = csv.reader(f,delimiter=',')
    
    for line_no, line in enumerate(csv_reader,1): # setting start index as 1 in enumerator 2nd parameter
        if line_no == 1:    # if line no is 1, print header data
            print('Header:')
            print(line)
            print('Data:')
        else:               # print row data
            print(line)


# Opening csv as a dictionary
with open(file_path,encoding='UTF8') as f:
    csv_reader = csv.DictReader(f)

    next(csv_reader)

    for dict in csv_reader:
        print(f"The area of {dict['name']} is {dict['area']} km2")
        print(dict)

# Opening as dictionary but with customer field names
field_names = ['Country Name','Area','Code2','Code3']
with open(file_path,encoding ='utf8') as f:
    csv_reader = csv.DictReader(f,field_names)

    for dict in csv_reader:
        print(dict)