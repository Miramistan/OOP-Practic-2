import csv
import time

cities_dict = {}
floors_dict = {}

t1 = time.time()
with open('address.csv', mode='r') as infile:
    reader = csv.reader(infile, delimiter=';')
    for row in reader:
        city = row[0]
        floor = row[3]
        if city in cities_dict.keys():
            cities_dict[city] += 1
        else:
            cities_dict[city] = 1

        if floor in floors_dict.keys():
            floors_dict[floor] += 1
        else:
            floors_dict[floor] = 1
t2 = time.time()

cities_dict.pop('city')
floors_dict.pop('floor')

for city in cities_dict.keys():
    print(city, cities_dict[city])
for floor in floors_dict.keys():
    print(floor, floors_dict[floor])

cities_dict = {}
floors_dict = {}

t3 = time.time()
with open("address.xml", mode='r') as infile:
    reader = infile.read().split('\n')
    for row in reader:
        city_index = row.find('city')
        floor_index = row.find('floor')
        if city_index != -1:
            city = row[city_index + len('city="') : row.find('"', city_index + len('city="'))]
            floor = row[floor_index + len('floor="') : row.find('"', floor_index + len('floor="'))]

            if city in cities_dict.keys():
                cities_dict[city] += 1
            else:
                cities_dict[city] = 1

            if floor in floors_dict.keys():
                floors_dict[floor] += 1
            else:
                floors_dict[floor] = 1
t4 = time.time()

for city in cities_dict.keys():
    print(city, cities_dict[city])
for floor in floors_dict.keys():
    print(floor, floors_dict[floor])

print(t2 - t1, t4 - t3)
