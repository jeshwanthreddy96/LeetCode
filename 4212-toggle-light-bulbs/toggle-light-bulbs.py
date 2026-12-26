class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        hash_b = {}
        for i in bulbs:
            if i not in hash_b:
                hash_b[i] = 1
            else:
                hash_b[i] +=1
        on = []
        for key,value in hash_b.items():
            if value%2 != 0:
                on.append(key)
                
        return sorted(on)
