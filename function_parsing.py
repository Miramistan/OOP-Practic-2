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

                # Structure of row is as followed:
                # [city, street, house, floor]
                # So at index 0 is city, at index 3 is floor.
                city = row[0]
                floor = row[3]

                # Check if we have key 'city' in dictionary 'cities_dict'
                if city in cities_dict.keys():
                    cities_dict[city] += 1  # We have so just add 1 to count
                else:
                    cities_dict[city] = 1  # We haven't so we create key 'city' with value '1'

                # Check if we have key 'floor' in dictionary 'floor_dict'
                if floor in floors_dict.keys():
                    floors_dict[floor] += 1  # We have so just add 1 to count
                else:
                    floors_dict[floor] = 1  # We haven't so we create key 'floor' with value '1'

        end_time = time.time()

    # Check if input file is xml.
    elif path[-3:] == "xml":
        start_time = time.time()

        with open(path, mode='r') as infile:
            reader = infile.read().split('\n')
            for row in reader:

                # Find label for city and floor
                city_index = row.find('city')
                floor_index = row.find('floor')

                # Check if we have these labels (example: header rows)
                if city_index != -1:

                    # As we have data in row looks like 'label="data"'
                    # We want to add length of the label's word to the indices
                    # Then take piece of the row start from these indices to next '"'
                    city = row[city_index + len('city="'): row.find('"', city_index + len('city="'))]
                    floor = row[floor_index + len('floor="'): row.find('"', floor_index + len('floor="'))]

                    # Check if we have key 'city' in dictionary 'cities_dict'
                    if city in cities_dict.keys():
                        cities_dict[city] += 1  # We have so just add 1 to count
                    else:
                        cities_dict[city] = 1  # We haven't so we create key 'city' with value '1'

                    # Check if we have key 'floor' in dictionary 'floor_dict'
                    if floor in floors_dict.keys():
                        floors_dict[floor] += 1  # We have so just add 1 to count
                    else:
                        floors_dict[floor] = 1  # We haven't so we create key 'floor' with value '1'

        end_time = time.time()

    # If input file is anything else.
    else:
        return None

    # Calculating time of parsing
    time_difference = end_time - start_time

    return {"cities": cities_dict, "floors": floors_dict, "time": time_difference}