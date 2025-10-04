def count_words(text):
    separate_words = text.split()
    return len(separate_words)

def count_chars(text):
    char_count = {}
    for char in text:
        if char.lower() in char_count:
            char_count[char.lower()] += 1
        else:
            char_count[char.lower()] = 1
    return char_count

def sort_on(items):
    return items["num"]

def sort_list(dictionary):
    new_dict = {}
    list = []
    for item in dictionary:
        new_dict['char'] = item
        new_dict['num'] = dictionary[item]
        list.append(new_dict)
        new_dict = {}
    list.sort(reverse=True, key=sort_on)
    return list