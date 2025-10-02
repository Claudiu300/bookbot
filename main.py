from stats import get_num_words, get_num_char, sort_letters

def main():
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")

    print("----------- Word Count ----------")
    print(f"Found {get_num_words()} total words")

    print("--------- Character Count -------")
    letter_count_list = sort_letters()
    for letter in letter_count_list:
        if letter["char"].isalpha():
            print(f"{letter["char"]}: {letter["num"]}")
    
    print("============= END ===============")

main()


