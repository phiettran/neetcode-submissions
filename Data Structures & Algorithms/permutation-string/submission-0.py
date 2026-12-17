class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        chars = [0] * 26 # intiialize s1 chars
        for char in s1: 
            chars[ord(char) - ord('a')] += 1 # add counts to chars
        k = len(s1) # find len of chars
        inclusion = [0] * 26 # initialize s2 chars
        left = 0 # initialize left ptr
        for right in range(len(s2)): # go through array
            inclusion[ord(s2[right]) - ord('a')] += 1 
            if (right - left + 1) == k: # if the current window is size k
                if inclusion == chars: # if 
                    return True
                inclusion[ord(s2[left]) - ord('a')] -= 1 
                left += 1 # move left pointer
        return False
