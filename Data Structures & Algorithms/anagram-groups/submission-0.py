class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mpp = {}

        for st in strs:

            ss = "".join(sorted(st))

            if ss in mpp:
                mpp[ss].append(st)
            else:
                mpp[ss] = [st]
        
        ans = []
        for key, value in mpp.items():
            ans.append(value)
        
        return ans
     
        
