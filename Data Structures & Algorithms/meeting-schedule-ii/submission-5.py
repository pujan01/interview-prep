"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        mp = {}
        for i in intervals:
            mp[i.start] = mp.get(i.start, 0) + 1
            mp[i.end] = mp.get(i.end, 0) - 1
        res = 0
        s = 0
        for i in sorted(mp.keys()):
            s += mp[i]
            res = max(res, s)
        return res