class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        arr = [0] * (len(nums) + 1)
        N = len(nums)
        for i in range(N):
            # como a operação de soma precisa de dois números, só faz sentido somar a partir do índice i = 1
            # entretanto, isso requer que o vetor de prefixos tenha 1 campo a mais
            arr[i + 1] = nums[i] + arr[i]

        for i in range(N):
            lsum = arr[i]
            rsum = arr[N] - arr[i + 1]

            if lsum == rsum:
                return i

        return -1
            