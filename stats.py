import sys

def get_book_text():
    path_to_book = sys.argv[1]
    with open(f"{path_to_book}") as f:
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

def print_report():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    book_path = sys.argv[1]

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")

    print("----------- Word Count ----------")
    print(f"Found {get_num_words()} total words")

    print("--------- Character Count -------")
    letter_count_list = sort_letters()

    for letter in letter_count_list:
        if letter["char"].isalpha():
            print(f"{letter["char"]}: {letter["num"]}")
    
    print("============= END ===============")
