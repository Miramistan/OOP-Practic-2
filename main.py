from function_parsing import parsing_file

path = ''

while path.casefold() != 'exit':

    print("Enter path to file with extension of xml or csv")
    print("To leave enter 'exit'")
    path = str(input())

    if path.casefold() == 'exit':
        continue

    parsed_data = parsing_file(path)

    if parsed_data is None:
        print("Invalid path to file")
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
