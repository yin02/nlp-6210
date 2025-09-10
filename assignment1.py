import re
from collections import Counter, defaultdict

# ============================================================
# Q1: Vocabulary Preprocessing
# ============================================================

def read_vocabulary(filename):
    """
    Reads in a given file specified by "filename" and processes it
    by removing punctuation, forcing lowercase, splitting into
    individual words, and removing numbers that might appear in
    the text.
    
    Args:
        filename: The name of the file to be processed.
    Returns:
        A list of unique words ordered by their frequency 
        (most frequent to least frequent).
    """
    # 1. Read file content
    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()

    # 2. Remove punctuation (keep only letters, numbers, and whitespace)
    text = re.sub(r"[^\w\s]", " ", text)

    # 3. Convert everything to lowercase
    text = text.lower()

    # 4. Remove digits
    text = re.sub(r"\d+", " ", text)

    # 5. Split into individual words
    words = text.split()

    # 6. Count word frequencies
    counter = Counter(words)

    # 7. Return unique words, sorted by frequency
    sorted_words = [word for word, _ in counter.most_common()]
    return sorted_words


# ============================================================
# Q2: Autocomplete Implementations
# ============================================================

# ---------------- Version 1: Prefix Dictionary ----------------
def process_data_prefix_dict(word_list):
    """
    Build a prefix dictionary where each prefix maps to a list of words
    sorted by frequency.
    Args:
        word_list: A list of words (possibly with duplicates).
    Returns:
        A dictionary mapping:
            prefix -> [(word, frequency), ...]
    """
    prefix_dict = defaultdict(list)
    counter = Counter(word_list)

    for word, freq in counter.items():
        for i in range(1, len(word) + 1):
            prefix = word[:i]
            prefix_dict[prefix].append((word, freq))

    # Sort candidates by frequency (descending)
    for prefix in prefix_dict:
        prefix_dict[prefix].sort(key=lambda x: x[1], reverse=True)

    return prefix_dict

def autocomplete_word_prefix(prefix, model):
    """
    Return the top-10 most frequent words starting with the given prefix.
    Uses the prefix dictionary model.
    """
    if prefix in model:
        return [word for word, _ in model[prefix][:10]]
    return []


# ---------------- Version 2: Trie ----------------
class TrieNode:
    def __init__(self):
        self.children = {}
        self.top_words = []  # Store (word, freq) for top candidates under this prefix

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, freq):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]

            # Update top words for this prefix
            node.top_words.append((word, freq))
            # Deduplicate and keep max frequency
            seen = {}
            for w, f in node.top_words:
                if w not in seen or f > seen[w]:
                    seen[w] = f
            # Sort by frequency and keep top 10
            node.top_words = sorted(seen.items(), key=lambda x: x[1], reverse=True)[:10]

    def search(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return []
            node = node.children[ch]
        return [w for w, _ in node.top_words]

def process_data_trie(word_list):
    """
    Build a Trie structure from a list of words.
    """
    counter = Counter(word_list)
    trie = Trie()
    for word, freq in counter.items():
        trie.insert(word, freq)
    return trie

def autocomplete_word_trie(prefix, model):
    """
    Return top-10 words that start with prefix using the Trie.
    """
    return model.search(prefix)


# ============================================================
# Testing Section
# ============================================================

if __name__ == "__main__":
    # Small sample list for quick testing
    words = ["the", "there", "their", "them", "the", "this", "that", "thee", "they"]

    # ---- Test Prefix Dictionary ----
    print("=== Prefix Dictionary Test ===")
    prefix_model = process_data_prefix_dict(words)
    print("Autocomplete 'th':", autocomplete_word_prefix("th", prefix_model))
    print("Autocomplete 'the':", autocomplete_word_prefix("the", prefix_model))
    print("Autocomplete 'tha':", autocomplete_word_prefix("tha", prefix_model))
    print("Autocomplete 'lo':", autocomplete_word_prefix("lo", prefix_model))

    # ---- Test Trie ----
    print("\n=== Trie Test ===")
    trie_model = process_data_trie(words)
    print("Autocomplete 'th':", autocomplete_word_trie("th", trie_model))
    print("Autocomplete 'the':", autocomplete_word_trie("the", trie_model))
    print("Autocomplete 'tha':", autocomplete_word_trie("tha", trie_model))
    print("Autocomplete 'lo':", autocomplete_word_trie("lo", trie_model))
