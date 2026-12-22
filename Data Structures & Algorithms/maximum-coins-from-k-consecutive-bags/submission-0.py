class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        def slide(segments):
            segments.sort()
            n = len(segments)
            res = window = 0
            j = 0
            for i in range(n):
                end = segments[i][0] + k - 1
                while j < n and segments[j][1] <= end:
                    l, r, c = segments[j]
                    window += (r - l + 1) * c
                    j += 1
                partial = 0
                if j < n and segments[j][0] <= end:
                    partial = (end - segments[j][0] + 1) * segments[j][2]
                res = max(res, window + partial)
                if j > i:
                    l, r, c = segments[i]
                    window -= (r - l + 1) * c
                else:
                    j = i + 1
            return res

        forward = [[l, r, c] for l, r, c in coins]
        backward = [[-r, -l, c] for l, r, c in coins]
        return max(slide(forward), slide(backward))
