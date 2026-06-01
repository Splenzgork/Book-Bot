from typing import TypedDict

class CharacterCount(TypedDict):
    char: str
    num: int

def word_count(file):
	with open(file) as f:
		file_contents = f.read()
	words = file_contents.split()
	num_words = len(words)
	print(f"Found {num_words} total words")

    
def char_count(file) -> dict[str, int]:
    char_counts = {}
    with open(file) as f:
        file_contents = f.read()
    for char in file_contents:
        char = char.lower()
        if char in char_counts:
            char_counts[char] += 1
        else:
            char_counts[char] = 1
    return char_counts

def sort_on(CharacterCount: CharacterCount) -> int:
    return CharacterCount["num"]

def sort_dicts(ch_counts: dict[str, int]) -> list[CharacterCount]:
    
    char_count_list: list[CharacterCount] = []
    for ch in ch_counts:
        if ch.isalpha():  
            char_count_list.append({"char": ch, "num": ch_counts[ch]})
            #print(char_count_list)
    char_count_list.sort(reverse=True, key=sort_on)
    
    return char_count_list