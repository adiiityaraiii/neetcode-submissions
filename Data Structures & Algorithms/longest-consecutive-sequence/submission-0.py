class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        st = set()

        ans = 0

        for num in nums:
            st.add(num)
        
        for num in st:
            if (num - 1) not in st:
                x = num
                cnt = 0
                while x in st:
                    cnt += 1
                    x += 1
                ans = max(ans, cnt)
        
        return ans