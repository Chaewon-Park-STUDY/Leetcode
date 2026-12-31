# 풀이1) 모든 부분 문자열 확인
# i: 부분 문자열의 첫 글자 위치, j: 마지막 글자 위치 -> j = i일 때가 한 글자 자기 자신
# s[i:j + 1]을 잘라서 뒤집은 것([::-1])과 같으면 palindrome
# Time: O(n^3), Space: O(n)
class Solution:
    def countSubstrings(self, s: str) -> int:
        num = 0
        for i in range(len(s)):
            for j in range(i, len(s)):
                substring = s[i:j + 1]
                if substring == substring[::-1]:
                    num += 1
        return num