class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        dic = {
            "2" : "abc",
            "3" : "def",
            "4" : "ghi",
            "5" : "jkl",
            "6" : "mno" ,
            "7" : "pqrs",
            "8" : "tuv",
            "9" : "wxyz"
        }
        res = []
        def b(index,path):
            if index == len(digits):
                res.append(path)
                return
            for i in dic[digits[index]]:
                b(index+1,path+i)
        b(0,"")
        return res
            