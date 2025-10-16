# CS 122 Fall 2023 Project 8 Group Manager
# Author: Madeline Luu
# Partner: 
# Description: Use lists and dictionaires to create a group manager


# Required functions
d = {}

def create_group(d): 
    # Creates a new group and group properties
    print("** Create new group **")
    while True:
        group_name = input("Enter group name (empty to cancel): ")
        group_name = group_name.strip()

        if len(group_name) == 0:
            break
        elif group_name in d:
            print("Group '", group_name, "' already exists")
        else:
            d[group_name] = {'_fields_': []}
            while True: 
                field_name = input("Enter field name (empty to stop): ")
                field_name = field_name.strip()
                
                if len(field_name) == 0:
                    break
                elif field_name in d:
                    print("Field '", field_name, "' already exists")
                else:
                    d[group_name]['_fields_'].append(field_name)
                    
    return d



def list_groups(d): 
    # Lists group names and number of properties

    print("** List of groups **")
    for group_name in sorted(d):
        properties = ", ".join(d[group_name]['_fields_'])
        print(group_name, ":", str(len(d[group_name]['_fields_'])), "properties", "(", properties, ")")



def add_group_data(d): 
    # Adds data to a group for each group property
    
    print("** Add group data **")
    list_groups(d)

    while True:
        group_name = (input("Enter group (empty to cancel): ")).strip()

        if len(group_name) == 0:
            break
        elif group_name not in d:
            print("Group does not exist.")
        elif group_name in d:
            new_data = {}

            for field in d[group_name]['_fields_']:
                value = input("Enter {}: ".format(field)).strip()
                new_data[field] = value

            # Add the new data to the group
            d[group_name].setdefault('_data_', []).append(new_data)

    return d
            



def list_group_data(d): 
    # List all data for a group
    print("** List group data **")
    list_groups(d)

    while True:
        group_name = input("Enter group name (empty to cancel): ")
        group_name = group_name.strip()

        if len(group_name) == 0:
            break
        elif group_name not in d:
            print("Group does not exist")
        elif group_name in d:
            group_data = d[group_name].get('_data_', [])
            
            for i, entry in enumerate(group_data):
                print("{} {}".format(i, ", ".join("{} = {}".format(key, value) for key, value in entry.items())))

        

# Header
print(">> Welcome to Group Manager <<")
print("This program creates groups with dynamic properties.")
print("")

# Input loop

while True:
    command = input("Command (empty or X to quit, ? for help): ")
    command = command.strip().upper()

    if command == "?":
        s = ["?:", "C:", "A:", "G:", "L:", "X:"]
        t = [ "List commands", "Create a new group", "Add data to a group", "List groups", "List data for a group", "Exit"]
        for i in range(len(s)):
            print(s[i], t[i])

    elif command == "X" or len(command) == 0:
        break

    elif command == "C":
        create_group(d)
    elif command == "G":
        list_groups(d)
    elif command == "A":
        add_group_data(d)
    elif command == "L":
        list_group_data(d)
        



# Resources
# .setdefault method: https://www.geeksforgeeks.org/python-dictionary-setdefault-method/
# .format method: https://www.w3schools.com/python/ref_string_format.asp 