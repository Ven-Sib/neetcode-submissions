class Solution:
    def canJump(self, nums: List[int]) -> bool:
        if nums[0] == 0 and len(nums) > 1:
            return False

        l, r = 0, 0

        while r < len(nums) - 1:
            farthest = r

            for i in range(l, r + 1):
                farthest = max(farthest, i + nums[i])

            if farthest == r:
                return False

            l = r + 1
            r = farthest

        return True