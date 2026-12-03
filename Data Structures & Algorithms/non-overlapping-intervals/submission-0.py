class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x:x[1])
        res = []
        prevend = intervals[0][1]
        for i in range(1,len(intervals)):
            if prevend > intervals[i][0]:
                res.append(intervals[i])
            else:
                prevend = intervals[i][1]
        return len(res)