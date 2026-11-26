class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        mem = {0: -1}
        total = 0

        for idx, val in enumerate(nums):
            total += val
            r = total % k

            # calcula e verifica se o resto r já foi calculado, indexa caso seja a primeira ocorrência
            if r not in mem:
                mem[r] = idx 
            
            # verifica o tamanho do array comparando o índice atual 
            # do resto r com o que está armazenado
            elif idx - mem[r] > 1:   
                return True


        return False