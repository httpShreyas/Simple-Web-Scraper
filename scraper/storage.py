import csv
import os 

def save_to_csv(books, filename = "data/books.csv"):
    if not books: 
        print("No books to save")
        return
    filepath = filename 
    file_exists = os.path.exists(filepath)

    with open(filepath, "a", newline ="", encoding = "utf-8") as f:
        writer = csv.DictWriter(f, fieldnames = ["title", "rating", "price", "url"])

        if not file_exists:
            writer.writeheader()
        writer.writerows(books)