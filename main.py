from stats import count_words
from stats import count_characters
from stats import separate_dicts
from stats import sort_on
import sys

def get_book_text(file_path):
    book_text = ""
    with open(file_path) as f:
        book_text = f.read()
    return book_text

def main():
    try:
        argument = sys.argv[1]
        print(f"You provided: {argument}")
    except IndexError:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    source = get_book_text(sys.argv[1])
    num_words = count_words(source)
    num_chars = count_characters(source)
    for_report = separate_dicts(num_chars)
    for_report.sort(reverse=True, key=sort_on)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for each in for_report:
        print(f"{each["char"]}: {each["num"]}")
    print("============= END ===============")

main()






