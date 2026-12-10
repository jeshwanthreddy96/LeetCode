class Solution(object):
    def findMaxAverage(self, nums, k):
        l = 0
        w_s = 0
        max_s = float('-inf')

        for i in range(len(nums)):
            w_s += nums[i]
            if i-l+1 == k:
                if w_s > max_s:
                    max_s = w_s
                w_s -= nums[l]
                l+=1
        return max_s/float(k)