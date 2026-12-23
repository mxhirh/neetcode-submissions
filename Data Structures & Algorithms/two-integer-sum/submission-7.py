class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hashmap = {} #map num to index

        for i, n in enumerate(nums): #loop through nums array fetching index and value
            diff = target - n # difference is equal to the target value minus n
            if diff in hashmap:
                return[hashmap[diff],i]
            hashmap[n] = i
        return 
        