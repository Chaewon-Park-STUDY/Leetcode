from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        vocab=defaultdict(list)  
        for elem in strs:
            count_letter=[0]*26
            for _ in elem:
                count_letter[ord(_)-ord('a')]+=1
            vocab[tuple(count_letter)].append(elem) 
        return list(vocab.values())