class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        """
        :type jewels: str
        :type stones: str
        :rtype: int
        """

        hash_s = {}
        for i in stones:
            if i not in hash_s:
                hash_s[i] = 1
            else:
                hash_s[i] +=1
        z = []
        for i in jewels:
            if i in stones:
                z.append(i)
        c = 0
        for key,value in hash_s.items():
            if key in z:
                c += hash_s[key]
        return c
