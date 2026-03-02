# HW3 — Which author used more unique words?
# Book 1: Les Misérables by Victor Hugo
# Book 2: All's Well That Ends Well by William Shakespeare

import requests


def download_book(url, filename):
    """
    Downloads a book from a URL and saves it
    :param url: the url for the book
    :param filename: the file to save it as
    :return: None
    """
    response = requests.get(url)
    print(f"Downloading {filename}... Status: {response.status_code}")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(response.text)


def count_unique_words(filename):
    """
    Counts the number of unique words in a text file
    :param filename: the file to read
    :return: the number of unique words
    """
    unique_words = []
    special_chars = ",.?!;:'\"\n()[]_*—-0123456789"

    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.lower()
            for c in special_chars:
                line = line.replace(c, "")
            words = line.split()
            for word in words:
                if word not in unique_words and len(word) > 0:
                    unique_words.append(word)

    return len(unique_words)


# Download both books
download_book("https://www.gutenberg.org/cache/epub/135/pg135.txt", "book1.txt")
download_book("https://www.gutenberg.org/cache/epub/2246/pg2246.txt", "book2.txt")

# Count unique words in each book
book1_count = count_unique_words("book1.txt")
book2_count = count_unique_words("book2.txt")

print(f"\nVictor Hugo (Les Misérables): {book1_count} unique words")
print(f"William Shakespeare (All's Well That Ends Well): {book2_count} unique words")

# Compare
if book1_count > book2_count:
    print("\nVictor Hugo used more unique words!")
else:
    print("\nWilliam Shakespeare used more unique words!")
