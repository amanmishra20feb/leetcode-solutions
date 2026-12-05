class Solution(object):
    def findKthLargest(self, nums, k):
        heap = nums

        heapq.heapify(heap)

        while len(heap) > k:
            heapq.heappop(heap)

        return heap[0]
       