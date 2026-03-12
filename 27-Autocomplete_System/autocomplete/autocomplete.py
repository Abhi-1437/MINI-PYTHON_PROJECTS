from .trie import Trie

class AutocompleteSystem:
    def __init__(self):
        self.trie = Trie()

    def load_data(self, file_path):
        with open(file_path, "r") as file:
            for line in file:
                word = line.strip()
                if word:
                    self.trie.insert(word)

    def get_suggestions(self, prefix, top_k=5):
        results = self.trie.search(prefix)

        # Sort by frequency (highest first)
        results.sort(key=lambda x: x[1], reverse=True)

        return [word for word, freq in results[:top_k]]