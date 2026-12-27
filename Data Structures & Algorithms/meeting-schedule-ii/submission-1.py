"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        sortedStartTimes = sorted(interval.start for interval in intervals)
        sortedEndTimes = sorted(interval.end for interval in intervals)
        rooms = 0
        maxRooms = 0
        sIndex = 0
        eIndex = 0
        print(sortedStartTimes)
        print(sortedEndTimes)
        while sIndex < len(intervals):
            if sortedStartTimes[sIndex] < sortedEndTimes[eIndex]:
                rooms += 1
                maxRooms = max(maxRooms, rooms)
                sIndex += 1
            else:
                rooms -= 1
                eIndex += 1
        return maxRooms