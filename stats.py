def get_num_words():
    with open("books/frankenstein.txt") as f:
        file_contents = f.read()

    words_list = file_contents.split()

    return len(words_list)