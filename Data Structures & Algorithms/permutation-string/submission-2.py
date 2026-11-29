class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0
        count = {}
        while l < len(s2):
            if s2[l] in s1:
                for c in s1:
                    count[c] = 1 + count.get(c, 0)
                r = l
                while r < len(s2) and s2[r] in count and count[s2[r]] > 0:
                    count[s2[r]] -= 1
                    r += 1
                if len(s2[l:r]) == len(s1):
                    return True
            l += 1
        return False
                