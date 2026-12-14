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
        return not stack