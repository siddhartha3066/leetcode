class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {}

        for i in range(len(nums)):
            pos[nums[i]] = i

        for a, b in operations:
            index = pos[a]
            nums[index] = b

            pos[b] = index
            del pos[a]

        return nums
