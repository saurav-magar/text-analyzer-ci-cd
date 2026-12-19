from text_analyzer import (count_words, count_characters, count_vowels, find_longest_word, count_word_frequency)

user_text = input("Enter your string: ")

counted_words = count_words(user_text)
counted_characters = count_characters(user_text)
counted_vowels = count_vowels(user_text)
longest_word = find_longest_word(user_text)
word_frequency = count_word_frequency(user_text)

print(f"\n---- Text Analysis Results ----\n")
print(f"Total words count: {counted_words}")
print(f"Total characters count: {counted_characters}")
print(f"Total vowels count: {counted_vowels}")
print(f"Longest word: {longest_word}")
print(f"Word frequency: \n{word_frequency}")