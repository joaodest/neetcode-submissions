class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * n

        left, right = 0, n - 1
        
        for i in range(n - 1, -1, -1):
            lval = nums[left] ** 2
            rval = nums[right] ** 2
            
            if lval > rval:
                ans[i] = lval
                left += 1
            else:
                ans[i] = rval
                right -= 1

        return ans
            





        
