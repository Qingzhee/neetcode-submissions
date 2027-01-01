import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        book = {}
        for i in nums:
            book[i] = book.get(i, 0)+1

        heap = []
        for key,v in book.items():
            heapq.heappush(heap, [-v, key])

        ans = []
        for i in range(k):
            x = heapq.heappop(heap)
            ans.append(x[1])
        return ans