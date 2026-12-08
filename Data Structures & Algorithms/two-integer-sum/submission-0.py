class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        for i in range(len(nums)):
            p=i+1
            while(p<len(nums)):
                if(nums[i]+nums[p]==target):
                    return([i,p])
                p+=1

            
        