class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            cur = nums[i]
            need = target - cur
            if need in seen:
                return [seen[need],i]
            seen[cur] = i
        return []





        # for i in range(0,len(nums)):
        #     for j in range(i+1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i,j]
        