from heapq import heappop, heappush
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap: list[tuple[int, list[int]]] = []
        for pt in points:
            # add each points
            # for each pt calculate the x and y squared distance from the origin 
            heappush(heap, (pt[0] ** 2 + pt[1] ** 2, pt))
        res = []
        for _ in range(k):
            _, pt = heappop(heap)
            res.append(pt)
        return res