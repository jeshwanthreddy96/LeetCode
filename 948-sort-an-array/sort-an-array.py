class Solution(object):
    def sortArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        if len(nums) <= 1:
            return nums

        mid= len(nums)//2

        left_arr = self.sortArray(nums[:mid])
        right_arr = self.sortArray(nums[mid:])

        return self.merge(left_arr,right_arr)

    def merge(self,left,right):
        result = []
        i,j = 0,0
        n,m = len(left),len(right)

        while i < n and j < m:
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])
        
        return result
