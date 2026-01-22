import sys
from stats import (get_num_words, 
                   get_book_text, 
                   get_chars_dict,
                   chars_dict_to_sorted_list, 
                   )


def main():
    if len(sys.argv) < 2:
        print("Usuage: python3 main.py <path_to_book>")
        sys.exit(1)
    path = sys.argv[1]



    # It will take the path and read the file
    text = get_book_text(path)

    # It will split the words and count it in numbers
    num_words = get_num_words(text)

    # It will print the Nunber of same repetetive words
    chars_dict = get_chars_dict(text)

    chars_sorted_list = chars_dict_to_sorted_list(chars_dict)
    print_report(path, num_words , chars_sorted_list)


def print_report(book_path , num_words , chars_sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    
    for item in chars_sorted_list:
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")



main()