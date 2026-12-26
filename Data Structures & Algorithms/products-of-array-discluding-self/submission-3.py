class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * (len(nums))

        # For prefix
        # nums = 1 [1, 2, 4, 6] -> prefix outside would be 1
        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        
        # res would be [1, 1, 2, 8]

        # For postfix
        # nums = [1, 2, 4, 6] -> postfix outside would be just 1
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
# postfix  48  24  6
        # [48, 24, 12, 8]
        return res