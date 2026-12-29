#Problem 1

#  Python's heapq is a min-heap, so negating every number makes the largest original values the smallest (most negative) values—putting the true largest element at the root (nums[0]).
#  heapq.heapify(nums) arranges those negated values into a valid min-heap in $O(n)$ time.
#  Each heappop extracts the current smallest negated value (the next largest original number), so after $k$ pops you have the $k$-th largest element.
#  Negating res at the end (-res) converts it back to its original value.

#T: O(n + klogn)
#S: O(1)

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        for i in range(len(nums)):
            nums[i] = -nums[i]

        heapq.heapify(nums)

        for i in range(k):
            res = heapq.heappop(nums)

        return -res