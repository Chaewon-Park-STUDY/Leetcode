# 풀이1) stack - 여는 괄호만 stack에 append
# Time: O(n), Space: O(n) - n: s 길이
class Solution:
    def isValid(self, s: str) -> bool:
        pair = {')': '(', '}': '{', ']': '['}   # 닫는 괄호 → 짝인 여는 괄호
        stack=[]
        for bracket in s:
            if bracket in pair:  
                if not stack or stack[-1]!=pair[bracket]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(bracket)
        return not stack   #처음에 return True를 했다가 반례-->  "(("