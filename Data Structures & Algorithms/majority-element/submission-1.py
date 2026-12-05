class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hmp = {}
        for i in range(len(nums)):
            hmp[nums[i]] = hmp.get(nums[i], 0) + 1
        cnt = 0
        mx = 0
        for num, val in hmp.items():
            if val > cnt:
                cnt = val
                mx = num
        return mx
