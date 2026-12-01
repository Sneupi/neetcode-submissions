class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        i0 = 0
        i1 = len(numbers) - 1
        num = numbers[i0] + numbers[i1]

        while i0 < i1:
            if num == target:
                return [i0 + 1, i1 + 1]
            elif num > target:
                i1 -= 1
            else:
                i0 += 1
            num = numbers[i0] + numbers[i1]
            
        return [-1, -1]