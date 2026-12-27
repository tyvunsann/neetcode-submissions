class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Given an array of integers `numbers` that is sorted in non-decreasing order, return the indices of two numbers

        # THIS IS A 1 INDEXED ARRAY

        # index1 < index 2 and cannot be equal
        prevMap = {}
        
        for i, n in enumerate(numbers):
            diff = target - n
            if diff in prevMap:
                return [prevMap[diff] + 1, i + 1]
            prevMap[n] = i
        return []