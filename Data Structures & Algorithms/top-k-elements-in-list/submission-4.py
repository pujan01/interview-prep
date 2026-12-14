class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        maxFreq = 0 
        for num in nums:
            freq[num] += 1
            maxFreq = max(maxFreq, freq[num])

        buckets = [[] for _ in range(maxFreq + 1)]
        for fr in freq:
            buckets[freq[fr]].append(fr)

        count = 0 
        res = []
        for i in range(maxFreq, 0, -1):
            res.extend(buckets[i])
            count += len(buckets[i])
            if count >= k: 
                return res 
        return res 