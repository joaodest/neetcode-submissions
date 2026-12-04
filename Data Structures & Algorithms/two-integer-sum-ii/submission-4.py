class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Array já ordenado. Logo, não é necessário verificar cada par
       
        for i in range(len(numbers)):
            l, r = i + 1, len(numbers) - 1
            while l <= r:
                # cálculo do termo do meio
                mid = l + (r - l) // 2
                diff =  target - numbers[i] 

                if numbers[mid] == diff:
                    return [i + 1, mid + 1]
                elif diff > numbers[mid] :
                    l = mid + 1
                elif diff < numbers[mid]:
                    r = mid - 1
        return []
