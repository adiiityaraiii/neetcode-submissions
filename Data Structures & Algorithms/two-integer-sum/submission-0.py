class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mpp = dict()

        for i in range(len(nums)):
            x = target - nums[i]
            if x in mpp:
                return [mpp[x], i]
            else:
                mpp[nums[i]] = i;