class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n_s = set(nums)
        z = []
        for i in range(1,len(nums)+1):
            if i not in n_s:
                z.append(i)
        return z