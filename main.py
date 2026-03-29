import re

import requests


def load_words(words_file):
    with open(words_file, "r", encoding="utf-8") as file:
        return {line.strip() for line in file if line.strip()}


def get_text(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text


def iter_words(text):
    for match in re.finditer(r"\S+", text):
        yield match.group(0)


def count_word_frequencies(text, words_to_count):
    frequencies = {word: 0 for word in words_to_count}

    for word in iter_words(text):
        if word in frequencies:
            frequencies[word] += 1

    return frequencies


def main():
    words_file = "words.txt"
    url = "https://eng.mipt.ru/why-mipt/"

    words_to_count = load_words(words_file)
    text = get_text(url)
    frequencies = count_word_frequencies(text, words_to_count)

    print(frequencies)


if __name__ == "__main__":
    main()
