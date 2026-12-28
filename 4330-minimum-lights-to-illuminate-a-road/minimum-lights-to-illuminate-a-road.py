class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)
        
        for i, power in enumerate(lights):
            if power > 0:
                diff[max(0, i - power)] += 1
                diff[min(n, i + power + 1)] -= 1
                
        ans = 0
        active_lights = 0
        unlit_streak = 0
        
        for i in range(n):
            active_lights += diff[i]
            if active_lights > 0:
                ans += (unlit_streak + 2) // 3
                unlit_streak = 0
            else:
                unlit_streak += 1
                
        return ans + (unlit_streak + 2) // 3
