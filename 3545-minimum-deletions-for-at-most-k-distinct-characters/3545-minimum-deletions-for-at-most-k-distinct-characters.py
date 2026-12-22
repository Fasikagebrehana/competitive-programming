class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = defaultdict(int)
        for n in s:
            freq[n] += 1
        store = list(freq.items())
        store = sorted(store, key=lambda x: x[1])
        # print(store)
        if len(store) == k:
            return 0
        min_del = 0
        n = 0
        while n < len(store) - k:
            min_del += store[n][1]
            n += 1
        # print(min_del)
        return min_del