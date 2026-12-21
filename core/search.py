# ==========================================
# CAMPUSCONNECT - STUDENT SEARCH USING TRIE
# ==========================================


# TRIE NODE
class TrieNode:

    def __init__(self):
        self.children = {}
        self.is_end = False


# TRIE DATA STRUCTURE
class Trie:

    def __init__(self):
        self.root = TrieNode()

    # INSERT USERNAME
    def insert(self, username):

        current = self.root

        username = username.lower()

        for char in username:

            if char not in current.children:
                current.children[char] = TrieNode()

            current = current.children[char]

        current.is_end = True

    # SEARCH USERNAMES BY PREFIX
    def search(self, prefix):

        current = self.root

        prefix = prefix.lower()

        for char in prefix:

            if char not in current.children:
                return []

            current = current.children[char]

        return self.get_words(current, prefix)

    # FIND ALL MATCHING USERNAMES
    def get_words(self, node, prefix):

        results = []

        if node.is_end:
            results.append(prefix)

        for char, child in node.children.items():

            results.extend(
                self.get_words(child, prefix + char)
            )

        return results


# ==========================================
# GLOBAL TRIE OBJECT
# ==========================================

student_trie = Trie()


# ==========================================
# ADD STUDENT USERNAME
# ==========================================

def add_username(username):

    student_trie.insert(username)


# COMPATIBILITY WITH APP.PY
def insert_username(username):

    student_trie.insert(username)


# ==========================================
# SEARCH STUDENTS
# ==========================================

def search_students(prefix):

    return student_trie.search(prefix)


# COMPATIBILITY WITH APP.PY
def search_prefix(prefix):

    return student_trie.search(prefix)