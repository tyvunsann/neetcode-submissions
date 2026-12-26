class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Optimal Solution O(n)
        numSet = set(nums)
        longest = 0

        for n in numSet:
            length = 0
            # Check if it is the start of the sequence
            if (n - 1) not in numSet:
                length = 1
                while (n + length) in numSet:
                    length += 1
                longest = max(length, longest)
        return longest