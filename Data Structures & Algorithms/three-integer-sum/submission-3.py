class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
                # i,j and k should be unique indexes
        # we want nums i nums j nums k to == 0
        clean = sorted(nums)
        triplets = set()
        for k in range(len(clean)):
            left = k + 1
            right = len(clean) - 1
            target = -(clean[k])
            while left < right:
                curr = clean[left] + clean[right]
                # if left and right equal target
                    # add triplet
                if curr == target:
                    triplets.add((clean[left], clean[right], clean[k]))
                    left += 1
                    right -= 1
                elif curr < target:
                    left += 1
                else:
                    right -= 1
        return [list(t) for t in triplets]