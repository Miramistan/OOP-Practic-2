import csv
import time

class File:
    def __init__(self, path):
        self.path = path
        self.cities_dict = {}
        self.floors_dict = {}
        self.supported_extensions = ['xml', 'csv']

    def is_extension_supported(self):
        return self.get_extension() in self.supported_extensions

    def is_path_valid(self):
        try:
            open(self.path, mode='r')
            return 1
        except IOError:
            return 0

    def get_extension(self):
        return self.path[-3:]

    def get_floors(self):
        return self.floors_dict

    def get_cities(self):
        return self.cities_dict

    def read(self):
        pass

class CSVFile(File):
    def read(self):

        start_time = time.time()

        with open(self.path, mode='r') as infile:
            reader = csv.reader(infile, delimiter=';')
            for row in reader:

                # Structure of row is as followed:
                # [city, street, house, floor]
                # So at index 0 is city, at index 3 is floor.
                city = row[0]
                floor = row[3]

                # Check if we have key 'city' in dictionary 'cities_dict'
                if city in self.cities_dict.keys():
                    self.cities_dict[city] += 1  # We have so just add 1 to count
                else:
                    self.cities_dict[city] = 1  # We haven't so we create key 'city' with value '1'

                # Check if we have key 'floor' in dictionary 'floor_dict'
                if floor in self.floors_dict.keys():
                    self.floors_dict[floor] += 1  # We have so just add 1 to count
                else:
                    self.floors_dict[floor] = 1  # We haven't so we create key 'floor' with value '1'

        end_time = time.time()

        return end_time - start_time

class XMLFile(File):
    def read(self):

        start_time = time.time()

        with open(self.path, mode='r') as infile:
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
                    if city in self.cities_dict.keys():
                        self.cities_dict[city] += 1  # We have so just add 1 to count
                    else:
                        self.cities_dict[city] = 1  # We haven't so we create key 'city' with value '1'

                    # Check if we have key 'floor' in dictionary 'floor_dict'
                    if floor in self.floors_dict.keys():
                        self.floors_dict[floor] += 1  # We have so just add 1 to count
                    else:
                        self.floors_dict[floor] = 1  # We haven't so we create key 'floor' with value '1'

        end_time = time.time()

        return end_time - start_time