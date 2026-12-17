from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grams = defaultdict(list)

        for s in strs:
            word = "".join(sorted(s))
            grams[word].append(s)
        return list(grams.values())
