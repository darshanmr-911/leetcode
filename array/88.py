class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # num1 = [x for x in num1 if x != 0]
        res = []
        for i in range(m):
            res.append(nums1[i])

        for i in range(n):
            res.append(nums2[i])

        res.sort()

        for i in range(m + n):
            nums1[i] = res[i]