class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x:x[1])
        prev=intervals[0][1]
        c=0
        for start ,end in intervals[1:]:
            if start<prev:
                c+=1
            else:
                prev=end
        return c



            

        