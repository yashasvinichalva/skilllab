from collections import defaultdict

class TrieNode:
    def __init__(self):
        self.children = {}
        self.top_words = []   # store top 5 (word, frequency)
        self.is_end = False


class AutocompleteSystem:
    def __init__(self):
        self.root = TrieNode()
        self.freq = defaultdict(int)

    def insert(self, word, count=1):
        self.freq[word] += count
        node = self.root
        
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            
            node = node.children[ch]

            node.top_words.append((word, self.freq[word]))
            node.top_words = sorted(
                list(set(node.top_words)),
                key=lambda x: (-x[1], x[0])
            )[:5]

        node.is_end = True


    def build_system(self, words):
        for word, freq in words:
            self.insert(word, freq)


    def search(self, prefix):
        node = self.root
        
        for ch in prefix:
            if ch not in node.children:
                return []
            node = node.children[ch]

        return [word for word, _ in node.top_words]


data = [
    ("apple", 100),
    ("app", 80),
    ("application", 60),
    ("apply", 50),
    ("apt", 40),
    ("ape", 30),
    ("apex", 20)
]

system = AutocompleteSystem()
system.build_system(data)

print(system.search("ap"))
print(system.search("app"))