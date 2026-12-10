class Solution(object):
    def findJudge(self, n, trust):
        """
        :type n: int
        :type trust: List[List[int]]
        :rtype: int
        """
        people = []
        for i in range(1,n+1):
            people.append(i)
        for j in trust:
            if j[0] in people:
                people.remove(j[0])
        if len(people) != 1:
            return -1            
        candidate = people[0]
        trusted_by_count = 0
        for j in trust:
            if j[1] == candidate:
                trusted_by_count += 1
                
        if trusted_by_count == n - 1:
            return candidate
            
        return -1