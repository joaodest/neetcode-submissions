class NumArray:

    def __init__(self, nums: List[int]):
        # inicializa uma lista que armazena a soma acumulada de cada item quando um obj NumArray é instanciado
        self.prefix = []
        c = 0
        for num in nums:
            c+=num
            self.prefix.append(c)

    def sumRange(self, left: int, right: int) -> int:
        rsum = self.prefix[right]
        lsum = self.prefix[left - 1]  if left > 0 else 0
        # o índice a[i], com i = left - 1, é utilizado porque nosso array de prefixos armazena o valor acumulado
        #   0   1  2   3   4   5 
        # [-2,  0, 3, -5,  2, -1]
        # [-2, -2, 1, -4, -2, -3]
        # [2, 5] = 
        return rsum - lsum


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)