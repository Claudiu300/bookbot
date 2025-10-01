from stats import get_num_words

def get_book_text():
    with open("books/frankenstein.txt") as f:
        file_contents = f.read()
    
    return file_contents

def main():
    print(f"Found {get_num_words()} total words")

main()
