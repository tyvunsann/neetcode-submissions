class Solution:
    def trap(self, height: List[int]) -> int:
        # Each value height[i] represents the height of a bar, which has a width of 1.
        # Return the total amount of water that can be trapped between the bars

        # If there is a 0 in between two non-zero integers we can fill it up with rain water according to the minimum height

        # If there is a value smaller beside two bigger values we can fill it up with rain water
        # We can use two different pointers (one pointing to a bigger value, and one pointing to a value bigger than or equal to that value)
        l = 0
        r = len(height) - 1
        lMax, rMax = height[l], height[r]
        rainwater = 0

        while l < r:
            if lMax < rMax:
                l += 1
                lMax = max(height[l], lMax)
                rainwater += lMax - height[l]
            else:
                r -= 1
                rMax = max(height[r], rMax)
                rainwater += rMax - height[r]
        return rainwater