class Solution(object):
    def isIsomorphic(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s) != len(t):
            return False
        hash_s = {}
        hash_t = {}
        for i in range(len(s)):
            if s[i] not in hash_s:
                hash_s[s[i]] = i

        for i in range(len(t)):
            if t[i] not in hash_t:
                hash_t[t[i]] = i
        c_s = []
        c_t = []
        for char in s:
            c_s.append(hash_s[char])
        for char in t:
            c_t.append(hash_t[char])
        return c_s == c_t
