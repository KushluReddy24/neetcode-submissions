class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count=0
        seen=[]
        for i in nums:
            if i not in seen:
               seen.append(i)
        res=""
        if seen==nums:
            res=False
        else:
            res=True
        return res


