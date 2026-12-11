class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        z = ""
        c = 0
        for i in s:
            if i in z:
                z = z[z.index(i) + 1:]
            z += i
            c = max(c, len(z))
        return c



