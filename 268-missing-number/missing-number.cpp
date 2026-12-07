class Solution {
public:
    int missingNumber(vector<int>& nums) {
        int freq[10001] = {false};
        int i;
        for( i=0;i<nums.size();i++){
            freq[nums[i]] = true;
        }

        for(int i=0;i<nums.size();i++){
            if(freq[i] == false){
                return i;
            }
        }
        return i;
    }
};