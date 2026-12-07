class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict1 = collections.defaultdict(int)
        for i in nums:
            dict1[i] += 1
        return len(dict1) != len(nums)


