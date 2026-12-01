class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0
        count = {}
        for c in s1:
            count[c] = count.get(c, 0) + 1
        
        while l < len(s2):
            if s2[l] in count:
                window  = {}
                r = l
                s1Len = 0
                while r < len(s2) and s1Len < len(s1) and s2[r] in count:
                    window[s2[r]] = 1 + window.get(s2[r], 0)
                    r += 1
                    s1Len += 1
                if window == count:
                    return True
            l += 1
        return False
                