class Solution(object):
    def singleNumber(self, nums):
        c ={}
        for i in nums:
            if i not in c:
                c[i] = 1
            else:
                c[i] +=1
        for key,values in c.items():
            if values == 1:
                return key