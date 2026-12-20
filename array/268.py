class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        
        # for i in range(len(nums)+1):
        #     if i not in nums:
        #         return i

        n = len(nums)
        total = n * (n + 1) // 2

        return (total - sum(nums))