class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        result = []
        points = [(x**2 + y**2, (x, y)) for (x, y) in points]
        heapq.heapify(points)

        for i in range(k):
            (dist, t) = heapq.heappop(points)
            result.append(t)

        return result