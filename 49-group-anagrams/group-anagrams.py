class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        output = []
        hash_map = {}
        
        for i in strs:
            key = "".join(sorted(i))  
            if key not in hash_map:
                hash_map[key] = [i] 
            else:
                hash_map[key] += [i] 
                
        for values in hash_map.values():
            output.append(values)    
            
        return output
