import pytest
from text_analyzer import (count_words, count_characters, count_vowels, find_longest_word, count_word_frequency)

@pytest.mark.parametrize("user_text, expected_count",[
    ("Python is fun ", 3),
    ("Python", 1),
    ("", 0)
])
def test_count_words(user_text, expected_count):
    assert count_words(user_text) == expected_count

@pytest.mark.parametrize("user_text, expected_count",[
    ("Python",6),
    ("Hello World", 11),
    ("Hi   bro", 8),
    ("",0),
    (" ",1)
])
def test_count_characters(user_text, expected_count):
    assert count_characters(user_text) == expected_count

@pytest.mark.parametrize("user_text, expected_count",[
    ("Python",1),
    ("Hello World", 3),
    ("AEIOU", 5),
    ("Education",5),
    ("123 !@#", 0),
    ("",0)
])
def test_count_vowels(user_text, expected_count):
    assert count_vowels(user_text) == expected_count

@pytest.mark.parametrize("user_text, expected_text",[
    ("Python is amazing", "amazing"),
    ("I love backend development", "development"),
    ("Cat Dog Elephant", "Elephant"),
    ("Hello World", "Hello"),
    ("", ""),
    ("  ", "")
])
def test_find_longest_word(user_text, expected_text):
    assert find_longest_word(user_text) == expected_text

@pytest.mark.parametrize("user_text, output_dictionary",[
    ("python is fun", {"python" : 1, "is" : 1, "fun" : 1}),
    ("python python", {"python" : 2}),
    ("Python python PYTHON", {"python" : 3}),
    ("Hello World Hello", {"hello": 2, "world" : 1}),
    ("", {}),
    ("   ", {})
])
def test_count_word_frequency(user_text, output_dictionary):
    assert count_word_frequency(user_text) == output_dictionary