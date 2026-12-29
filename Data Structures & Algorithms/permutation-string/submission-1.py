class Solution:
    def checkInclusion(self, first: str, second: str) -> bool:
        k = len(first)
        n = len(second)

        if k > n:
            return False

        mpp1 = {}
        mpp2 = {}

        for i in range(k):
            mpp1[first[i]]  = mpp1.get(first[i], 0) + 1
            mpp2[second[i]] = mpp2.get(second[i], 0) + 1
        
        if mpp1 == mpp2:
            return True
        
        left = 0
        for i in range(k, n):
            mpp2[second[i]] = mpp2.get(second[i], 0) + 1
            mpp2[second[left]] = mpp2.get(second[left], 0) - 1

            if mpp2[second[left]] == 0:
                mpp2.pop(second[left])
            
            left = left + 1

            if mpp2 == mpp1:
                return True
        
        return False