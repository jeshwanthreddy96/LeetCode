class Solution {
public:
    bool isSubsequence(string s, string t) {
        string ans = "";
        int j=0;
        for(int i=0;i<s.size();i++){
            for(;j<t.size();j++){
                if(s[i] == t[j]){
                    ans.push_back(t[j]);
                    j++;
                    break;
                }
            }
        }
        return ans == s;
        
    }
};