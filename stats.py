def get_book_text(path):
    with open(path) as f: 
        return f.read()
    
def get_num_words(text):
    words = text.split()
    return len(words)

def get_chars_dict(text):
    chars = {}

    for c in text:
        lowered = c.lower()

        if lowered in chars:
            chars[lowered] += 1
        else : 
            chars[lowered] = 1

    return chars 

# A Function that takes a dictionary and returns the value of the "num" key
def sort_on(d):
    return d["num"]

def chars_dict_to_sorted_list(num_chars_dict):
    sorted_list = []
    for ch in num_chars_dict: 
        sorted_list.append({"char" : ch , "num" : num_chars_dict[ch]})
    sorted_list.sort(reverse=True , key=sort_on)
    return sorted_list