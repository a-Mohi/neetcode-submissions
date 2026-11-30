class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        Sum = 0
        res = 0
        hm = {0:1}
        for n in nums:
            Sum += n
            diff = Sum - k
            res += hm.get(diff, 0)
            hm[Sum] = hm.get(Sum, 0)+1
        return res