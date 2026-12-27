import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = {}

        for n in nums:
            result[n] = result.get(n,0) + 1

        heap = [(counter, number) for number, counter in result.items()]         

        heapq.heapify_max(heap)

    
        result = []
        for i in range(0, k):
            result.append(heapq.heappop_max(heap)[1])

        return result

