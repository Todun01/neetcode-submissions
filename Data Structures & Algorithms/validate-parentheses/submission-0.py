class Solution:
    def isValid(self, s: str) -> bool:
        bracs = {
            "(" : ")",
            "[" : "]",
            "{" : "}"
        }
        stack = []
        for c in s:
            if c in bracs:
                stack.append(c)
            else:
                if stack and c == bracs[stack[-1]]:
                    stack.pop()
                else:
                    return False
        return False if stack else True