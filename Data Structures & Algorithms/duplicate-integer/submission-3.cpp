using namespace std;
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_map<int, int> numMap;
        for(int i = 0; i < nums.size(); i++){
            numMap.insert({nums[i], i});
        }
        if(numMap.size() != nums.size()){
            return true;
        }

        return false;
    }
};