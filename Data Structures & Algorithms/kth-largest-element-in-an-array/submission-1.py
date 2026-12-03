class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # nums = list(set(nums))
        heapq.heapify(nums)
        # print(nums)
        return heapq.nlargest(k, nums)[-1]
