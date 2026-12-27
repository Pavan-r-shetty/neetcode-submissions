class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        res = {}

        for i, n in enumerate(numbers):
            residue = target-n
            if residue not in res:
                res[n] = i
            else:
                return [res[residue]+1, i+1]
        return []
