class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        answer = []
        answer.extend([1] * len(nums))
        l=1
        for j in range(len(nums)):
            answer[j] *= l
            l *= nums[j]
        r=1
        for j in range(len(nums)-1,-1,-1):
            answer[j] *= r
            r *= nums[j]
        return answer