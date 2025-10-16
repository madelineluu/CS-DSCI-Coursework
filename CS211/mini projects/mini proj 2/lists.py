def all_same(l: list) -> bool:
    if not l:  # Handling an empty list
        return True
    first_item = l[0]
    for item in l:
        if item != first_item:
            return False
    return True


def dedup(l:list) -> int:
    if not l:
        return []
    
    new_list = []
    last_item = False
    for item in l:
        if item != last_item:
            new_list.append(item)
            last_item = item

    return new_list


def max_run(l: list) -> int:
    if len(l) == 0:
        return 0

    max_run_length = 1
    current_run_length = 1

    for i in range(1, len(l)):
        if l[i] == l[i - 1]:
            current_run_length += 1
            if current_run_length > max_run_length:
                max_run_length = current_run_length
        else:
            current_run_length = 1

    return max_run_length
