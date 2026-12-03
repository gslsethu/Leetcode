class Solution:
    def haveConflict(self, event1: list[str], event2: list[str]) -> bool:
        s1,e1=event1
        s2,e2=event2
        return s1<=e2 and s2<=e1