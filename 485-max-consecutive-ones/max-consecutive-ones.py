class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        c = []
        count = 0
        for i in nums:
            if i == 1:
                count+=1
            else:
                c.append(count)
                count = 0
        c.append(count)
        return max(c) 