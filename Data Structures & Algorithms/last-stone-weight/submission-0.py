class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        heapq.heapify_max(stones)

        while len(stones) > 1:
            x = heapq.heappop_max(stones)
            y = heapq.heappop_max(stones)

            if x != y:
                rem = abs(x - y)
                heapq.heappush_max(stones, rem)
        
        if len(stones) == 1:
            return stones[0]
        else:
            return 0