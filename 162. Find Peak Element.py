#Iterative
class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        left = 0
        right = len(nums) - 1
        while left < right:
            mid = (left+right) // 2
            if nums[mid] < nums[mid+1]:
                left = mid+1
            else:
                right = mid
        
        return left

#Recursive
class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        def arePeaks(l, r):
            if l - r == 0: # 1 element
                if (l == 0 or nums[l-1] < nums[l]) and (len(nums)==l+1 or nums[r+1] < nums[r]): #border or strictly greater
                    return l
                else:
                    return -1
            
            mid = (l+r) // 2
        
            if nums[mid] < nums[mid+1]:
                return arePeaks(mid+1, r)
            else:
                return arePeaks(l, mid)

        return arePeaks(0, len(nums)-1)

            




           
