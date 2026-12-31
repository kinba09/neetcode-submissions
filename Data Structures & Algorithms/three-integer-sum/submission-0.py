class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        result = []
        nums.sort()

        for i, val in enumerate(nums):

            if val > 0:
                break
            
            if i > 0 and nums[i] == nums[i-1]:
                continue
            
            l, r = i+1, len(nums)-1
            #check for equal
            while l < r:
                x = nums[i] + nums[l] + nums[r]
                if x > 0:
                    r -=1
                elif x < 0:
                    l +=1
                else:
                    result.append([nums[i], nums[l], nums[r]])
                    l +=1
                    r -=1
                    # check again 
                    while l<r and nums[l] == nums[l-1]:
                        l +=1
        return result 



