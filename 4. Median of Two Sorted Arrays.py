class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        even = (len(nums1) + len(nums2)) % 2 == 0

        def solve(k, a_left: int, a_right: int, b_left: int, b_right: int) -> float:
            if a_left > a_right:
                return nums2[k - a_left]
            if b_left > b_right:
                return nums1[k - b_left]
            
            a_mid = (a_left + a_right) // 2
            b_mid = (b_left + b_right) // 2
            if a_mid + b_mid < k: 
                #cut smaller half
                if nums1[a_mid] > nums2[b_mid]: #cut lower half of a
                    return solve(k, a_left, a_right, b_mid+1, b_right)
                else: #cut lower half of b 
                    return solve(k, a_mid+1, a_right, b_left, b_right)
            else:
                if nums2[b_mid] < nums1[a_mid]:
                    return solve(k, a_left, a_mid-1, b_left, b_right)
                else:
                    return solve(k, a_left, a_right, b_left, b_mid-1)
            
        k = (len(nums1) + len(nums2)) // 2
        if not even:
            return solve(k, 0, len(nums1)-1, 0, len(nums2)-1)
        else:
            return (solve(k, 0, len(nums1)-1, 0, len(nums2)-1) +
            solve(k-1, 0, len(nums1)-1, 0, len(nums2)-1)) / 2
        



