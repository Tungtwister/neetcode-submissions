class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        idxs = {}

        for i in range(len(nums)):
            if nums[i] in idxs:
                return [idxs[nums[i]], i]
            rem = target - nums[i]
            idxs[rem] = i

        return []
        

