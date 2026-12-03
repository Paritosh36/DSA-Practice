class Solution(object):
    def removeDuplicates(self, nums):
        if len(nums) == 1:
            return 1
        i = 0
        j = 1
        while j < len(nums):
            if(nums[i] != nums[j]):
                i=i+1
                nums[i],nums[j]=nums[j],nums[i]
            
            j+=1
        return i+1


        