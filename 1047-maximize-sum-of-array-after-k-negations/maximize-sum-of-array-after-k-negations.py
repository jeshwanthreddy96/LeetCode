class Solution(object):
    def largestSumAfterKNegations(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        nums.sort()
        n = []
        p = []
        for i in nums:
            if i < 0:
                n.append(i)
            else:
                p.append(i)
        nlen = len(n)
        for i in range(min(k, nlen)):
            n[i] = -n[i]
        merge = n + p

        rem_k = k - min(k, nlen)

        if rem_k % 2 == 1:
            merge.sort()
            merge[0] = -merge[0]
            
        return sum(merge)