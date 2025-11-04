import csv

with open('address.csv', mode='r') as infile:
    reader = csv.reader(infile, delimiter=';')
    for row in reader:
        print(row[0], row[3])