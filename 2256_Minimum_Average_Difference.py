class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        k = 1
        s = []
        sum1 = 0
        # sum2 = sum(nums)
        l = sum(nums)
        for i in range(len(nums)):
            sum1 = sum1 + nums[i]
            d1 = sum1 // k
            k += 1
            # print(d1)
            # j = i+1
            # sum2 = 0
            # for j in range(i+1,len(nums)):
                
                # sum2 = sum2 + nums[j]
                
            # print(sum2)
            sum2 = l - sum1   
            t = len(nums) - i - 1
            if t == 0:
                d2 = 0
            else:
                d2 = sum2 // t
                
            # print(d2)
            
            t = abs(d1 - d2)
            s.append(t)
        
        min_val = min(s)
        min_index = s.index(min_val)

        return min_index
        