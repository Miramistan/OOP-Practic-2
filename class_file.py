import csv
import time

class File:
    def __init__(self, path):
        self.path = path
        self.floors_dict = {}
        self.rows_dict = {}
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

    def get_copies(self):
        return self.rows_dict

class CSVFile(File):
    def parse_floors(self):

        start_time = time.time()

        with open(self.path, mode='r') as infile:
            reader = csv.reader(infile, delimiter=';')
            for row in reader:

                # Structure of row is as followed:
                # [city, street, house, floor]
                # So at index 3 is floor.
                floor = row[3]

                # Check if we have key 'floor' in dictionary 'floor_dict'
                if floor in self.floors_dict.keys():
                    self.floors_dict[floor] += 1  # We have so just add 1 to count
                else:
                    self.floors_dict[floor] = 1  # We haven't so we create key 'floor' with value '1'

        end_time = time.time()

        return end_time - start_time

    def parse_copies(self):

        start_time = time.time()

        with open(self.path, mode='r') as infile:
            reader = csv.reader(infile, delimiter=';')
            for row in reader:

                hashable_row = " ".join(row)
                # Check if we have key 'row' in dictionary 'rows_dict'
                if hashable_row in self.rows_dict.keys():
                    self.rows_dict[hashable_row] += 1  # We have so just add 1 to count
                else:
                    self.rows_dict[hashable_row] = 1  # We haven't so we create key 'row' with value '1'

        end_time = time.time()

        return end_time - start_time

class XMLFile(File):
    def parse_floors(self):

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
                    floor = row[floor_index + len('floor="'): row.find('"', floor_index + len('floor="'))]

                    # Check if we have key 'floor' in dictionary 'floor_dict'
                    if floor in self.floors_dict.keys():
                        self.floors_dict[floor] += 1  # We have so just add 1 to count
                    else:
                        self.floors_dict[floor] = 1  # We haven't so we create key 'floor' with value '1'

        end_time = time.time()

        return end_time - start_time

    def parse_copies(self):

        start_time = time.time()

        with open(self.path, mode='r') as infile:
            reader = infile.read().split('\n')
            for row in reader:

                # Check if we have key 'row' in dictionary 'rows_dict'
                if row in self.rows_dict.keys():
                    self.rows_dict[row] += 1  # We have so just add 1 to count
                else:
                    self.rows_dict[row] = 1  # We haven't so we create key 'row' with value '1'

        end_time = time.time()

        return end_time - start_time