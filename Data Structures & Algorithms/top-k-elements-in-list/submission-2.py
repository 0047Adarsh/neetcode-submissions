class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = defaultdict(int)

        for num in nums:
            counter[num] += 1

        # sorted_counter = sorted(counter, key=lambda x: counter[x], reverse=True)

        # largest_elements = []
        # for i in range(k):
        #     largest_elements.append(sorted_counter[i])

        # return list(largest_elements)
        # return list(counter)
        heap = []

        for num in counter.keys():
            heapq.heappush(heap,(counter[num], num))

            if(len(heap)>k):
                heapq.heappop(heap)

        result = []

        for i in range(k):
            result.append(heapq.heappop(heap)[1])

        return result