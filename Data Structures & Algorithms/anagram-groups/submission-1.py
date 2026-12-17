from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)
        for word in strs: 
            sortWord = "".join(sorted(word))
            anagrams[sortWord].append(word)
        return list(anagrams.values())
        # set a hashmap for sorted words -> unsorted

        # for word in strs
            # sortWord = sorted(Word)
            # if the sortedWord is in anagrams 
                # add to sublist
            # else
                # create new sublist
