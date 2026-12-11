class Solution(object):
    def totalFruit(self, f):
        """
        :type fruits: List[int]
        :rtype: int
        """
        l = total = res = 0
        hash_f = {}
        for r in range(len(f)):
            hash_f[f[r]] = hash_f.get(f[r], 0) + 1
            total+=1
            while len(hash_f) > 2:
                hash_f[f[l]] -= 1
                if hash_f[f[l]] == 0:
                    del hash_f[f[l]]
                total -= 1
                l+=1
            res = max(res,total)
        return res


        