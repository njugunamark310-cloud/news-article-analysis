
# News  Article Analysis
# This program analyzes the words, paragraphs, and sentences of a news article.

import re


# Splitting of text in lowercase words without sorrounding panctuation
def get_words(text):
    return re.findall(r"\w+(?:['’.-]\w+)*", text.lower())


#Number of times the search word shows up
def count_specific_word(text, search_word):
    return text.lower().count(search_word.lower())


# To find the word that appears the most
def identify_most_common_word(text):
    word_frequency = {}

    # keeping a tally or count for each word
    for word in get_words(text):
        if word in word_frequency:
            word_frequency[word] += 1
        else:
            word_frequency[word] = 1

    # no words means there is nothing to pick
    if not word_frequency:
        return None

    return max(word_frequency, key=word_frequency.get)


# Average number of charecters per word
def calculate_average_word_length(text):
    words = get_words(text)

    # avoids dividing by zero on empty text
    if not words:
        return 0.0

    total_length = 0
    index = 0

    # part for going through the words one by one and their lengths
    while index < len(words):
        total_length += len(words[index])
        index += 1

    return total_length / len(words)


# Paragraphs are seperated by blank lines
def count_paragraphs(text):
    count = 0

    for paragraph in re.split(r"\n\s*\n", text):
        if paragraph.strip():
            count += 1

    return count



# panctuations part
def count_sentences(text):
    text = re.sub(r"\b(?:Inc|Dr|Mr|Mrs|Ms)\.", "", text)
    endings = re.findall(r"""[.!?]+["'”’)]*(?=\s|$)""", text)
    return len(endings)



# based from the news_article.txt
if __name__ == "__main__":
    with open("news_article.txt", "r", encoding="utf-8") as file:
        article = file.read()

    print("Most common word:", identify_most_common_word(article))
    print("Average word length:", calculate_average_word_length(article))
    print("Number of paragraphs:", count_paragraphs(article))
    print("Number of sentences:", count_sentences(article))

    # Interactive word search using a while loop
    while True:
        search_word = input("\nEnter a word to search (or 'quit' to stop): ")

        if search_word.lower() == "quit":
            print("Analysis finished.")
            break
        else:
            count = count_specific_word(article, search_word)

            if count == 1:
                print(f"The word '{search_word}' appears once.")
            else:
                print(f"The word '{search_word}' appears {count} times.")
