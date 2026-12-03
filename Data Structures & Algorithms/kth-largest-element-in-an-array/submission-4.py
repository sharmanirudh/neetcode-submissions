class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        def quick_select(left, right):
            nonlocal nums
            p = left
            for i in range(left, right):
                if nums[i] <= nums[right]:
                    nums[i], nums[p] = nums[p], nums[i]
                    p += 1
            nums[p], nums[right] = nums[right], nums[p]

            if p == len(nums) - k:
                return nums[p]
            if left <= len(nums) - k <= p - 1:
                return quick_select(left, p - 1)
            return quick_select(p + 1, right)

        return quick_select(0, len(nums) - 1)
