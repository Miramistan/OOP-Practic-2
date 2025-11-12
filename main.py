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

    cities_dict = parsed_data["cities"]
    floors_dict = parsed_data["floors"]
    time = parsed_data["time"]

    for city in cities_dict.keys():
        print(city, cities_dict[city])
    for floor in floors_dict.keys():
        print(floor, floors_dict[floor])

    print(time)

print("Program terminated")
