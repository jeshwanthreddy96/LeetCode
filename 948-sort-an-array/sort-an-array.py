class Solution(object):
    def sortArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        if len(nums) <= 1:
            return nums

        middle = len(nums) // 2
        left_half = self.sortArray(nums[:middle])
        right_half = self.sortArray(nums[middle:])

        return self.merge(left_half, right_half)

    def merge(self, left_half, right_half):
        sorted_nums = []
        left_index = 0
        right_index = 0

        while left_index < len(left_half) and right_index < len(right_half):
            if left_half[left_index] <= right_half[right_index]:
                sorted_nums.append(left_half[left_index])
                left_index += 1
            else:
                sorted_nums.append(right_half[right_index])
                right_index += 1

        sorted_nums.extend(left_half[left_index:])
        sorted_nums.extend(right_half[right_index:])

        return sorted_nums