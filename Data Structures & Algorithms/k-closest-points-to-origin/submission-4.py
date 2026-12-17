import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        min_heap = [(math.sqrt(x**2 + y**2), x, y) for x, y in points]
        heapq.heapify(min_heap)
        ans = []
        for i in range(k):
            _, x, y = heapq.heappop(min_heap)
            ans.append([x, y])
        return ans