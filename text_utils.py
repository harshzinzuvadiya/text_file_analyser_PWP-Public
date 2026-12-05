import re
from collections import Counter

def clean_words(text):
    """
    Convert text into lowercase words.
    Punctuation around words is removed by extracting alphabetic words.
    Email IDs should be removed by the caller before this function is used.
    """
    return re.findall(r"[a-zA-Z]+(?:'[a-zA-Z]+)?", text.lower())

def get_word_counts(words):
    """Return a dictionary containing each word and its frequency."""
    return dict(Counter(words))

def get_unique_words(words):
    """Return unique words in alphabetical order."""
    return sorted(set(words))

def get_top_words(frequency, limit=5):
    """Return the most frequent words, highest count first."""
    return sorted(frequency.items(), key=lambda item: (-item[1], item[0]))[:limit]
