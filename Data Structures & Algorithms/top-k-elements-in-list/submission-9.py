class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        res = sorted(count.items(),key = lambda x:-x[1])
        res = [i[0] for i in res][:k]
        return res