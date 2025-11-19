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

    time_floors = file_to_parse.parse_floors()
    floors = file_to_parse.get_floors()
    time_copies = file_to_parse.parse_copies()
    copies = file_to_parse.get_copies()

    for floor in floors.keys():
        print(floor, floors[floor])
    for copy in copies.keys():
        if copies[copy] > 1:
            print(f"{copy}, count: {copies[copy]}")

    print(f"time for floors: {time_floors}, time for copies: {time_copies}")

print("Program terminated")
