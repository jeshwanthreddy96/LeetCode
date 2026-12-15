class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        ans= []
        def b(nums,path):
            if path == len(nums):
                ans.append(nums)
            for i in nums:
                b(nums,path)
        for i in range(len(nums)):
            b(nums,[])
class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        ans = [[]]
        def b(nums, path):
            ans.append(path[:])
            for i in range(len(nums)):
                b(nums[i + 1:], path + [nums[i]])            
        for i in range(len(nums)):
            b(nums[i + 1:], [nums[i]])   
        return ans