class Solution:
    def maxArea(self, height: List[int]) -> int:
        # Brute Force Method
        l = 0
        r = len(height) - 1
        res = 0

        while l < r:
            area = (r -l) * min(height[l], height[r])
            res = max(res, area)

            # If left height is less than height right
            if height[l] < height[r]:
                l += 1
            else: # If they are equal or if left is greater than right
                r -= 1
        return res