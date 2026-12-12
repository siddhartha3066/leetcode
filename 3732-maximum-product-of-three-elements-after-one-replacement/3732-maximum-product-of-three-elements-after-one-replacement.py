
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()

        n = len(nums)

        return max(
            nums[0] * nums[1] * -100000,
            nums[0] * nums[n-1] * -100000,
            nums[n-2] * nums[n-1] * 100000,
            nums[0] * nums[1] * 100000
        )
