class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in range(0,len(nums)):
            if(nums[i] != 0):
                continue
            j=i+1
            while (j<len(nums) and nums[j] == 0):
                j+=1
            if(j<len(nums)):
                nums[i],nums[j] = (nums[j],nums[i])
            
                     