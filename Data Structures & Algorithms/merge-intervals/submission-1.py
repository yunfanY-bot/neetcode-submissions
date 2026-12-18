class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x:x[0])
        res = []
        i = 0
        n = len(intervals)
        while i < n:
            cur = intervals[i]
            if not res or res[-1][1]<cur[0]:
                res.append(cur)
            else:
                res[-1][1] = max(res[-1][1], cur[1])
            i+=1
        
        return res