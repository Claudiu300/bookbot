def get_book_text():
    with open("books/frankenstein.txt") as f:
        file_contents = f.read()
    
    return file_contents

def get_num_words():
    text_string = get_book_text()
    words_list = text_string.split()

    return len(words_list)

def get_num_char():
    text_string = get_book_text()   
    char_dict = {}

    for char in text_string.lower():
        if char not in char_dict:
            char_dict[char] = 1
        else:
            char_dict[char] += 1
    
    return char_dict

def sort_letters():
    sorted_list = []
    aux_dict = {}
    dict = get_num_char()
   
    for char in dict:
        sorted_list.append({"char": char, "num": dict[char]})
    
    sorted_list.sort(reverse=True, key=sort_on)

    return sorted_list

def sort_on(char_dict):
    return char_dict["num"]
