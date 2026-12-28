class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        lMax, rMax = height[l], height[r]
        rainwater = 0

        while l < r:
            if lMax < rMax:
                l += 1
                lMax = max(lMax, height[l])
                rainwater += lMax - height[l]
            else:
                r -= 1
                rMax = max(rMax, height[r])
                rainwater += rMax - height[r]
        return rainwater