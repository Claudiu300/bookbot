def get_book_text():
    with open("books/frankenstein.txt") as f:
        file_contents = f.read()
    
    return file_contents

def num_words_count():
    words_list = get_book_text().split()

    return len(words_list)

def main():
    print(f"Found {num_words_count()} total words")

main()
