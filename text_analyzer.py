def count_words(user_text: str) -> int:
    """
        This function takes texts from user and returns the number of words in the form of integer; It also handles the empty strings and handles multiple spaces between words;
    """
    user_words = user_text.split() # splitting the words on the basis of spaces using split method
    words_count = len(user_words) # storing the count of words 
    return words_count # returning the count of words

def count_characters(user_text: str) -> int:
    """
        This function takes user text as input and returns the total number of characters on it; It counts the number of spaces also
    """
    character_count = len(user_text)
    return character_count

def count_vowels(user_string: str) -> int:
    """
        This function counts the total number of vowels in user string and returns the count;
    """
    vowel_count = 0
    for char in user_string:
        if char.lower() in "aeiou":
            vowel_count += 1
    return vowel_count

def find_longest_word(user_string: str) -> str:
    """
        This function takes string from user and then returns the longest word from that string.
    """
    splitted = user_string.split()
    if len(splitted) == 0:
        return ""
    longest_word = splitted[0]
    for i in range(1, len(splitted)):
        if len(longest_word) < len(splitted[i]):
            longest_word = splitted[i]
    return longest_word

def count_word_frequency(user_string: str) -> dict:
    frequency_dictionary = {}
    splitted_string = user_string.split()
    for string in splitted_string:
        if string.lower() in frequency_dictionary:
            frequency_dictionary[string.lower()] += 1
        else:
            frequency_dictionary[string.lower()] = 1
    return frequency_dictionary
