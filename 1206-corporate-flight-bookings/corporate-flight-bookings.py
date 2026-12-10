class Solution(object):
    def corpFlightBookings(self, bookings, n):
        """
        :type bookings: List[List[int]]
        :type n: int
        :rtype: List[int]
        """
        ans = [0]*n
        for i,j,k in bookings:
            ans[i-1] += k
            if j < n:
                ans[j] -= k
        for i in range(1,n):
            ans[i] += ans[i-1]
        return ans