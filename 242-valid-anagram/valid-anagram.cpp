class Solution {
public:
    bool isAnagram(string s, string t) {
        if(s.size() != t.size()){
            return false;
        }
        int freq[256] = {0};
        for(int i=0;i<s.size();i++){
            freq[s[i]-'a']++;

        }
        int temp[256] = {0};
        for(int j=0;j<s.size();j++){
            temp[t[j]-'a']++;

        }
        for(int k=0;k<256;k++){
            if(freq[k] != temp[k]){
                return false;
            }
        }
        return true;
    }
};