class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res, tmp = [], []
        n = len(nums)
        def back(i):
            if i == n:
                res.append(tmp.copy())
                return res
            
            back(i+1)
            tmp.append(nums[i])
            back(i+1)
            tmp.pop()

        back(0)
        return res