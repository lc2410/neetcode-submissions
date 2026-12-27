class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        starts = []
        ends = []
        for iv in intervals:
            starts.append(iv.start)
            ends.append(iv.end)
        starts.sort()
        ends.sort()
        rooms = max_rooms = 0
        s = e = 0
        while s < len(intervals):
            if starts[s] < ends[e]:
                rooms += 1
                max_rooms = max(max_rooms, rooms)
                s += 1
            else:
                rooms -= 1
                e += 1
        return max_rooms