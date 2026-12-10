class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        sum1 = []
        t=0
        for i in nums:
            t+=i
            sum1.append(t)
        return sum1