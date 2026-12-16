class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        check={}
        find=0
        for i in range(len(nums)):
            find=target-nums[i]
            if find in check:
                return[check[find], i]
            check[nums[i]]=i


            
