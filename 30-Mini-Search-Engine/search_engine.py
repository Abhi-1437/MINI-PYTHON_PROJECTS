import os
import re
from collections import defaultdict

DOC_FOLDER = "doc"

index = defaultdict(set)
documents = {}

def tokenize(text):
    return re.findall(r'\b\w+\b', text.lower())

def build_index():
    for filename in os.listdir(DOC_FOLDER):
        filepath = os.path.join(DOC_FOLDER, filename)

        if filename.endswith(".txt"):
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
                documents[filename] = content

                words = tokenize(content)
                for word in words:
                    index[word].add(filename)

def search(query):
    words = tokenize(query)
    results = None

    for word in words:
        if word in index:
            if results is None:
                results = index[word]
            else:
                results = results.intersection(index[word])
        else:
            return []

    return results if results else []

def show_content(files, query):
    q = query.lower()

    for file in files:
        print(f"\n📄 {file}")
        lines = documents[file].split("\n")

        for line in lines:
            if q in line.lower():
                print("  >", line.strip())

def main():
    print("Building index...")
    build_index()
    print("Search Engine Ready!\n")

    while True:
        query = input("Search (or 'exit'): ")

        if query.lower() == "exit":
            break

        results = search(query)

        if results:
            show_content(results, query)
        else:
            print("No results found.")

if __name__ == "__main__":
    main()