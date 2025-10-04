from stats import count_words, count_chars, sort_list
import sys

def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
    return file_contents

def print_result(path_to_book,word_count,char_list_sorted):
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path_to_book}...")
    print("----------- Word count -----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count ---------")
    for item in char_list_sorted:
        if item['char'].isalpha():
            print(f"{item['char']}: {item['num']}")
            
    print("============= END =============")

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path_to_book = sys.argv[1]
    file_content = get_book_text(path_to_book)
    word_count = count_words(file_content)
    char_count = count_chars(file_content)
    char_list_sorted = sort_list(char_count)
    print_result(path_to_book,word_count, char_list_sorted)
   
main()