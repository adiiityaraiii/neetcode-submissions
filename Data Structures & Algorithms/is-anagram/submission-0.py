class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if (len(s) != len(t)):
            return False

        mpp1 = dict()
        mpp2 = dict()

        for ch in s:
            mpp1[ch] = mpp1.get(ch, 0) + 1;
        
        for ch in t:
            mpp2[ch] = mpp2.get(ch, 0) + 1;
        
        return mpp1 == mpp2