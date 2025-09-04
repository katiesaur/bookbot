def count_words(text):
    word_list = []
    word_list = text.split()
    number_of_words = len(word_list)
    return number_of_words

def count_characters(text):
    lowercase_text = text.lower()
    result = {}
    for letter in lowercase_text:
        if letter in result:
            result[letter] += 1
        else:
            result[letter] = 1
    return result

def separate_dicts (characters):
    result = []
    for keys in characters:
        if keys.isalpha():
            result.append(dict(char= keys, num= characters[keys]))
        else:
            continue
    return result

def sort_on (items):
    return items["num"]