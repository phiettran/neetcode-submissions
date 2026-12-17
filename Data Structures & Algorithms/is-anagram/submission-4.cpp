class Solution {
public:
    bool isAnagram(string s, string t) {
        if(s.size() != t.size()){
            return false;
        }

        unordered_map<char, int> sMap;
        for(int i = 0; i < s.size(); i++){
            sMap[s[i]]++;
        }

        for(int j = 0; j < t.size(); j++){
            if(sMap.count(t[j])){
                sMap[t[j]]--;
            }
        }

        for(const auto& pair : sMap){
            if(pair.second != 0){
                return false; 
            }
        }
        return true; 
    }
};
