class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = {i: i for i in range(len(s))}
        size = [1] * len(s)
        def find(u):
            if u == parent[u]:
                return u
            else:
                parent[u] = find(parent[u])
                return parent[u]
                
        def union(u, v):
            pu, pv = find(u), find(v)
            if pu == pv:
                return 
            if size[pu] < size[pv]:
                parent[pu] = pv
                size[pv] += size[pu]
            else:
                parent[pv] = pu
                size[pu] += size[pv]
            
        for a, b in pairs:
            union(a, b)
        # print(parent)
        collect = defaultdict(list)
        for i in range(len(s)):
            root = find(i)
            collect[root].append(s[i])
        # print(collect)
        # sort in reverse
        for p in collect:
            collect[p].sort(reverse=True)
        answer = []
        for i in range(len(s)):
            root = find(i)
            temp = collect[root].pop()
            answer.append(temp)
        return "".join(answer)