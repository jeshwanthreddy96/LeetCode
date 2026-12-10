class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        c = {}
        for i in s:
            if i not in c:
                c[i] = 1
            else:
                c[i] += 1
        z = []
        for key , values in c.items():
            if values == 1:
                z.append(key)
        if z == []:
            return -1
        l = float('inf')
        for i in z:
            c = s.find(i)
            l = min(l,c)
        return l
