class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        meta = {}
        for i in nums:
            if i not in meta:
                meta[i] = 1
            else:
                meta[i] += 1
        
        data = sorted(meta.items(), key=lambda item: item[1], reverse=True)
        var = [data[j][0] for j in range(k)]
        return var