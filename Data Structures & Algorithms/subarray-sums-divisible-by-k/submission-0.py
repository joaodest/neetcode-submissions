class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        prefix = {0: 1}
        total = 0
        acc = 0 

        for idx, val in enumerate(nums):
            acc += val
            remain = acc % k

            total += prefix.get(remain, 0)
            prefix[remain] = prefix.get(remain, 0) + 1


        return total 
                

