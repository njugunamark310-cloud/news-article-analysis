# News  Article Analysis
# This program analyzes the words, paragraphs, and sentences of a news article.

import re 

# Splitting of text in lowercase words without sorrounding panctuation
def get_words(text):
    return re.findall(r"\w+(?:['’.-]\w+)*", text.lower())

#Number of times the search word shows up
def count_specific_word(text, search_word):
    return get_words(text).count(search_word.lower())



# Function to identify the most common word
def identify_most_common_word(text):
    words = text.lower().split()

    word_frequency = {}

    for word in words:
        if word in word_frequency:
            word_frequency[word] += 1
        else:
            word_frequency[word] = 1

    most_common_word = max(word_frequency, key=word_frequency.get)

    return most_common_word

sample_text = "apple pie apple cake apple"

result = identify_most_common_word(sample_text)

print(result)

# Function to calculate average word length
def calculate_average_word_length(text):
    words = text.split()

    total_length = 0

    for word in words:
        total_length += len(word)

    average_length = total_length / len(words)

    return float(average_length)

sample_text = "apple pie cake"

result = calculate_average_word_length(sample_text)

print(result)

# Function to count paragraphs
def count_paragraphs(text):
    paragraphs = text.split("\n\n")

    return len(paragraphs)

sample_text = "First paragraph.\n\nSecond paragraph.\n\nThird paragraph."

result = count_paragraphs(sample_text)

print(result)

# Function to count sentences 
def count_sentences(text):
    count = 0

    for charecter in text:
        if charecter in ".!?":
            count += 1

    return count

sample_text = "Python is interesting. I enjoy learning it! Do you?"

result = count_sentences(sample_text)

print(result)



