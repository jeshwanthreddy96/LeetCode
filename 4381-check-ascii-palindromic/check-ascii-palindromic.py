class Solution(object):
    def isPalindromic(self, s):
        """
        :type s: str
        :rtype: bool
        """
        if len(s) == 0:
            return True
        if len(s) == 1:
            return s == 'f'

        pairs = {('f', 'f'), ('n', 'v'), ('v', 'n')}
        l = 0
        r = len(s) - 1
        while l <= r:
            if (s[l], s[r]) in pairs:
                l += 1
                r -= 1
            else:
                return False
        return True
