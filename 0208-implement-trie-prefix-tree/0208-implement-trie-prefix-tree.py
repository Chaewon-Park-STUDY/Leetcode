from collections import defaultdict

class TrieNode:
    def __init__(self):
        self.children = defaultdict(TrieNode)  # 없는 글자면 새 노드 자동 생성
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
                return node.is_end  # 여기서 끝나는 단어를 넣은 적 있는지
            if word[idx] not in node.children:  # 바로 접근하면 defaultdict가 노드를 만들어버림
                return False
            else:
                return check(node.children[word[idx]], idx + 1)
        return check(self.root, 0)
        

    def startsWith(self, prefix: str) -> bool:
        def check(node, idx):
            if idx == len(prefix):
                return True    # 끝까지 왔으면 이 접두사로 시작하는 단어가 있음
            if prefix[idx] not in node.children:
                return False   # 중간에 길이 끊김
            else:
                return check(node.children[prefix[idx]], idx + 1)
        return check(self.root, 0)
            


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)