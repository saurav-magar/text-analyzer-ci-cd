from text_analyzer import (count_words, count_characters, count_vowels, find_longest_word, count_word_frequency)

def test_count_words():
    assert count_words("Python is fun") == 3
    assert count_words("Python") == 1
    assert count_words("") == 0
    assert count_words("Python    is    fun") == 3
    assert count_words("     ") == 0

def test_count_characters():
    assert count_characters("Python") == 6
    assert count_characters("Hello World") == 11
    assert count_characters("Hi   bro") == 8
    assert count_characters("") == 0
    assert count_characters(" ") == 1

def test_count_vowels():
    assert count_vowels("Python") == 1
    assert count_vowels("Hello World") == 3
    assert count_vowels("AEIOU") == 5
    assert count_vowels("Education") == 5
    assert count_vowels("123 !@#") == 0
    assert count_vowels("") == 0

def test_find_longest_word():
    assert find_longest_word("Python is amazing") == "amazing"
    assert find_longest_word("I love backend development") == "development"
    assert find_longest_word("Cat Dog Elephant") == "Elephant"
    assert find_longest_word("Hello World") == "Hello"
    assert find_longest_word("") == ""
    assert find_longest_word("    ") == ""

def test_count_word_frequency():
    assert count_word_frequency("python is fun") == {"python" : 1, "is" : 1, "fun" : 1}
    assert count_word_frequency("python python") == {"python" : 2}
    assert count_word_frequency("Python python PYTHON") == {"python" : 3}
    assert count_word_frequency("Hello World Hello") == {"hello": 2, "world": 1}
    assert count_word_frequency("") == {}
    assert count_word_frequency("   ") == {}