class Solution:
    def isValid(self, s: str) -> bool:
        
        mapping = {'(':')','{':'}','[':']'}
        stack = []
        for ch in s:

            if ch in mapping:
                stack.append(ch)

            elif stack and mapping[stack[-1]]==ch:
                stack.pop()
                
            else:
                return False


        return True if not stack else False  