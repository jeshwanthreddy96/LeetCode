class Solution(object):
    def maxArea(self, h):
        """
        :type height: List[int]
        :rtype: int
        """
        max_a = 0
        l=0
        r=len(h)-1
        while l < r:
            b = r - l
            height = min(h[l],h[r])
            max_a = max(max_a,height*b)

            if h[l] < h[r]:
                l+=1
            else:
                r-=1
        return max_a