# CS 122 Fall 2023 Project 7 List
# Author: Madeline Luu
# Partner: 
# Description: Create functions to manage list using user input



# Required functions (pass for now)
def cmd_help():
    command_list = ["Add", "Delete", "List", "Clear"]
    command_description = ["Add to list", "Delete information", "List information", "Clear list"]
    max_length = get_max_list_item_size(command_list)
        
    if len(command_list) == len(command_description):
                
        # Print results
        print("*** Available commands ***")

        for i in range(len(command_list)):
            print(pad_right(command_list[i], max_length - len(command_list[i])), pad_left(command_description[i], 5))

        print("Empty to exit")

    else:
        pass


def cmd_add(t):
    while True:
        new_element = input("Enter information (empty to stop): ")

        if len(new_element) > 0:
            t.append(new_element)
            print("Added, item count =", str(len(t)))
        else:
            break
    

def cmd_delete(t):
    for i in range(len(t)):
        print(pad_right(str(i), 2), t[i])

    while True:
        delete_num = input("Enter number to delete (empty to stop): ")

        if delete_num.isdigit() == True and 0 <= int(delete_num) < len(t):
            t.pop(int(delete_num))

            # Reprint new list
            for i in range(len(t)):
                print(pad_right(str(i), 2), t[i])

            if len(t) == 0:
                print("All items deleted")
                break
        
        elif len(delete_num) == 0:
            break
        else:
            print("Invalid input, number must be integer within list range.")


def cmd_list(t):
    print("List contains", str(len(t)), "item(s)")

    for items in t:
        print(items)


def cmd_clear(t):
    print(str(len(t)), "item(s) removed, list empty")
    
    for i in range(len(t)):
        t.pop(0)


def get_max_list_item_size(t):
    max_word_length = 0

    for i in range(len(t)):
        if len(t[i]) > max_word_length:      
                max_word_length = len(t[i])
        else:
            pass
            
    return max_word_length


# Formatting functions from p6
def pad_string(data, size, direction, pad_character):
    if direction == "left" or direction == "Left":
        result = size * pad_character + data

    if direction == "right" or direction == "Right":
        result = data + size * pad_character

    return result


def pad_left(data, size, pad_character = " "):
    result = pad_string(data, size, "left", pad_character)

    return result

def pad_right(data, size, pad_character = " "):
    result = pad_string(data, size, "right", pad_character)

    return result


list = []


# Input loop
while True:
    entry = input("Enter a command (? for help): ")
    entry = entry.strip().lower()

    if len(entry) == 0:
        break
    elif entry == "?":          
        cmd_help()
    elif entry == "add":
        cmd_add(list)    
    elif entry == "delete":
        cmd_delete(list)
    elif entry == "list":
        cmd_list(list)
    elif entry == "clear":
        cmd_clear(list)
    else:
        break
