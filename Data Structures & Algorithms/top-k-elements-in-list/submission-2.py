class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0)  + 1
        
        pq = []

        for key, value in freq.items():
            heapq.heappush(pq, (value, key))

            if len(pq) > k:
                heapq.heappop(pq)
        
        ans = []

        while len(pq) > 0:
            num = heapq.heappop(pq)[1]
            ans.append(num)

        return ans
