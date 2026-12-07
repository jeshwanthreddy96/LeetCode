class Solution(object):
    def uniqueOccurrences(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        occ = {}
        for i in arr:
            if i not in occ:
                occ[i] = 1
            else:
                occ[i] += 1
        repeat = []
        for value in occ.values():
            if value not in repeat:
                repeat.append(value)
            else:
                return False
        return True