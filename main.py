from class_file import File, XMLFile, CSVFile

path = ''

while path.casefold() != 'exit':

    print("Enter path to file with extension of xml or csv")
    print("To leave enter 'exit'")
    path = str(input())

    if path.casefold() == 'exit':
        continue

    file_to_parse = File(path)

    if not file_to_parse.is_extension_supported():
        print("Extension not supported")
        continue

    if not file_to_parse.is_path_valid():
        print("Incorrect path to file")
        continue

    if file_to_parse.get_extension() == 'xml':
        file_to_parse = XMLFile(path)
    if file_to_parse.get_extension() == 'csv':
        file_to_parse = CSVFile(path)

    time = file_to_parse.read()
    cities = file_to_parse.get_cities()
    floors = file_to_parse.get_floors()

    for city in cities.keys():
        print(city, cities[city])
    for floor in floors.keys():
        print(floor, floors[floor])

    print(time)

print("Program terminated")
