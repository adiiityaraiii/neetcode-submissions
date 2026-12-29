class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        ans = []

        for i in range(k):
            if len(q) == 0:
                q.append(nums[i])
            else:
                while len(q) != 0 and q[-1] < nums[i]:
                    q.pop()
                q.append(nums[i])
        
        ans.append(q[0])

        left = 0
        for i in range(k, len(nums)):
            if nums[left] == q[0]:
                q.popleft()
            
            left = left + 1

            while len(q) != 0 and q[-1] < nums[i]:
                q.pop()
            q.append(nums[i])
        
            ans.append(q[0])
        
        return ans

            
