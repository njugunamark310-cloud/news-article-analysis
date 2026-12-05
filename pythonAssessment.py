# News  Article Analysis
# This program analyzes the words, paragraphs, and sentences of a news article.

import re 

# Splitting of text in lowercase words without sorrounding panctuation
def get_words(text):
    return re.findall(r"\w+(?:['’.-]\w+)*", text.lower())

#Number of times the search word shows up
def count_specific_word(text, search_word):
    return get_words(text).count(search_word.lower())

# To find the word that appears the most

def identify_most_common_word(text):
    word_frequency = {}

    # keeping a tally or count for each word
    for word in get_words(text):
       if word in word_frequency:
           word_frequency[word] += 1
       else:
           word_frequency[word] = 1



