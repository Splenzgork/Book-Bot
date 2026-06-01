from stats import word_count
from stats import char_count
from stats import sort_dicts
import sys

if len(sys.argv) < 2:
	print("Usage: python3 main.py <path_to_book>")
	sys.exit(1)

filepath = sys.argv[1]

print("============ BOOKBOT ============\n"
f"Analyzing book found at {filepath}...\n"
"----------- Word Count ----------")

word_count(filepath)

print("--------- Character Count ----------")

letters = sort_dicts(char_count(filepath))
for letter in letters:
	print(f"{letter['char']}: {letter['num']}")

#ALALALALALAALALALALALALAAL