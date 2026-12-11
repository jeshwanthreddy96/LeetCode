class Solution(object):
    def maxVowels(self, s, k):
        v = "aeiou"
        l = 0
        c = 0
        t = 0
        for r in range(len(s)):
            if s[r] in v:
                c+=1
            if r-l+1 > k:
                if s[l] in v:
                    c-=1
                l+=1
            if r-l+1 == k:
                t = max (t,c)
        return t