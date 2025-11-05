import csv
import time

def parsing_file(path: str):
    """Parse XML or CSV file and count cities and floors with measure time."""

    cities_dict = {}
    floors_dict = {}

    # Check if input file is csv.
    if path[-3:] == "csv":
        start_time = time.time()

        with open(path, mode='r') as infile:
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

        end_time = time.time()

    # Check if input file is xml.
    elif path[-3:] == "xml":
        start_time = time.time()

        with open(path, mode='r') as infile:
            reader = infile.read().split('\n')
            for row in reader:
                city_index = row.find('city')
                floor_index = row.find('floor')
                if city_index != -1:
                    city = row[city_index + len('city="'): row.find('"', city_index + len('city="'))]
                    floor = row[floor_index + len('floor="'): row.find('"', floor_index + len('floor="'))]

                    if city in cities_dict.keys():
                        cities_dict[city] += 1
                    else:
                        cities_dict[city] = 1

                    if floor in floors_dict.keys():
                        floors_dict[floor] += 1
                    else:
                        floors_dict[floor] = 1

        end_time = time.time()

    # If input file is anything else.
    else:
        return None

    return [cities_dict, floors_dict, end_time - start_time]