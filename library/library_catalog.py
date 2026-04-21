import csv
from datetime import datetime

class Book:
    def __init__(self, title, author, publication_year):
        self.title = title
        self.author = author
        self.publication_year = publication_year
    
    def __eq__(self, other):
        return self.title == other.title and self.author == other.author

def validate_year(anio):
    try:
        year = int(anio)
        if year > 0 and year <= datetime.now().year:
            return year
        else:
            return 0
    except ValueError:
        return 0

def load_catalog(filename):
    books = []
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        next(reader)  #saltea header
        for row in reader:
            if row[0] == "":
                continue
            if row[1] == "":
                row[1] = "Unknown Author"
            row[2] = validate_year(row[2])
            book = Book(row[0], row[1], row[2])
            if book not in books:
                books.append(book)
            
    return books

def group_books(books):
    group_by_author = {}
    group_by_year = {}

    for book in books:
        if book.author == "Unknown Author":
            if book.publication_year not in group_by_year:
                group_by_year[book.publication_year] = []
            group_by_year[book.publication_year].append(book)
        else:
            if book.author not in group_by_author:
                group_by_author[book.author] = []
            group_by_author[book.author].append(book)
    return group_by_author, group_by_year



if __name__ == "__main__":
    books = load_catalog("./library/sample_catalog.csv")
    by_author, by_year = group_books(books)

    print("--- BY AUTHOR ---")
    for author, titles in by_author.items():
        print(f"Author: {author}")
        for book in titles:
            print(f"  - {book.title} ({book.publication_year})")

    print("\n--- UNKNOWN AUTHOR (by year) ---")
    for year, titles in by_year.items():
        print(f"Year: {year}")
        for book in titles:
            print(f"  - {book.title}")