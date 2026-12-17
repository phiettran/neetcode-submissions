class Solution {
public:
    bool isAnagram(string s, string t) {
        if(s.size() != t.size()){
            return false;
        }

        unordered_map<char, int> sMap;
        for(int i = 0; i < s.size(); i++){
            if(sMap.count(s[i])){
                sMap[s[i]]++;
            }
            else{
            sMap.insert({s[i], 1});
            }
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
