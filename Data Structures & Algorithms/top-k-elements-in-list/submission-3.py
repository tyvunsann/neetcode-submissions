class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        
        for n in nums:
            count[n] = 1 + count.get(n, 0)
        
        # Reverse the list

        revArr = []

        for num, cnt in count.items():
            revArr.append([cnt, num])
        revArr.sort()

        res = []

        while len(res) < k:
            res.append(revArr.pop()[1])
        return res
