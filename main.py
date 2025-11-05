import csv
from bs4 import BeautifulSoup
import bs4
import time

cities = {}
floors = {}

t1 = time.time()
with open('address.csv', mode='r') as infile:
    reader = csv.reader(infile, delimiter=';')
    for row in reader:
        city = row[0]
        floor = row[3]
        if city in cities.keys():
            cities[city] += 1
        else:
            cities[city] = 1

        if floor in floors.keys():
            floors[floor] += 1
        else:
            floors[floor] = 1
t2 = time.time()
cities.pop('city')
floors.pop('floor')
for city in cities.keys():
    print(city, cities[city])
for floor in floors.keys():
    print(floor, floors[floor])

cities = {}
floors = {}

t5 = time.time()
with open("address.xml", mode='r') as infile:
    reader = infile.read().split('\n')
    for row in reader:
        city_index = row.find('city')
        floor_index = row.find('floor')
        if city_index != -1:
            city = row[city_index + 6 : row.find('"', city_index + 6)]
            floor = row[floor_index + 7 : row.find('"', floor_index + 7)]

            if city in cities.keys():
                cities[city] += 1
            else:
                cities[city] = 1

            if floor in floors.keys():
                floors[floor] += 1
            else:
                floors[floor] = 1
t6 = time.time()

for city in cities.keys():
    print(city, cities[city])
for floor in floors.keys():
    print(floor, floors[floor])

print(t2 - t1, t6 - t5)
