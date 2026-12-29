class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        cntZeroes = 0
        totalProd = 1

        for num in nums:
            if num == 0:
                cntZeroes += 1
                if cntZeroes > 1:
                    return [0] * len(nums)
            else:
                totalProd *= num
        
        ans = []
        for num in nums:
            if cntZeroes == 0:
                k = totalProd // num
                ans.append(k)
            else:
                if num != 0:
                    ans.append(0)
                else:
                    ans.append(totalProd)

        return ans
