class Solution(object):
    def minWindow(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        if len(t) > len(s):
            return ""
        hash_t ={}
        hash_s = {}
        for i in t:
            hash_t[i] = hash_t.get(i,0) + 1
        l = have = 0
        total = len(hash_t)
        res = [-1,-1]
        res_len = float("inf")
        for r in range(len(s)): 
            hash_s[s[r]]= hash_s.get(s[r],0) + 1
            if s[r] in hash_t and hash_s[s[r]] == hash_t[s[r]]:
                have +=1
            while have == total:
                if (r-l+1) < res_len:
                    res = [ l , r]
                    res_len = r-l+1
                hash_s[s[l]] -= 1
                if s[l] in hash_t and hash_s[s[l]] < hash_t[s[l]]:
                    have-=1
                l+=1
        
        return s[res[0]:res[1]+1]