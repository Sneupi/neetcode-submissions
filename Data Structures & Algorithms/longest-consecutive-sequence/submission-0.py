class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hset = set(nums)
        max_length = 0
        # find all sequences
        for num in hset:
            # iterate only on new sequence start
            if num - 1 not in hset:
                cur = num
                while cur + 1 in hset:
                    cur += 1
                length = 1 + cur - num
                if length > max_length:
                    max_length = length
        return max_length

