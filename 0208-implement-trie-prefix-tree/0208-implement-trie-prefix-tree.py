from collections import defaultdict

class TrieNode:
    def __init__(self):
        self.children = defaultdict(TrieNode)
        self.is_end = False

class Trie:

    def __init__(self):
        self.root=TrieNode()
        

    def insert(self, word: str) -> None:
        def dfs(node,idx):
            if idx==len(word):
                node.is_end=True
                return
            dfs(node.children[word[idx]], idx+1)
        dfs(self.root,0)
    
        
    
    def search(self, word: str) -> bool:
        def check(node, idx):
            if idx == len(word):
                return node.is_end  
            if word[idx] not in node.children:  
                return False
            else:
                return check(node.children[word[idx]], idx + 1)
        return check(self.root, 0)
        

    def startsWith(self, prefix: str) -> bool:
        def check(node, idx):
            if idx == len(prefix):
                return True    
            if prefix[idx] not in node.children:
                return False  
            else:
                return check(node.children[prefix[idx]], idx + 1)
        return check(self.root, 0)
            


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)