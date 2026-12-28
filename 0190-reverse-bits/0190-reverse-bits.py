


# 풀이1) dfs로 n을 2로 나눈 나머지를 순서대로 붙여 reverse binary문자열을 만들고, 
# 32자리까지 0으로 채운 뒤 십진수로 변환
# Time: O(1) - 항상 32비트, Space: O(1)
class Solution:
    def reverseBits(self, n: int) -> int:
        binary = ''

        def dfs(n):
            nonlocal binary
            binary += str(n % 2)
            if n < 2:
                return
            dfs(n // 2)
        dfs(n)
        binary += "0" * (32 - len(binary))  # reverse binary
        return int(binary, 2)