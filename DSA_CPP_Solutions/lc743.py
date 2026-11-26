import heapq
from collections import defaultdict


class Solution(object):
    def networkDelayTime(self, times, n, k):
        """
        :type times: List[List[int]]
        :type n: int
        :type k: int
        :rtype: int
        """
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))

        # (elapsed_time, node)
        min_heap = [(0, k)]
        shortest = {}

        while min_heap:
            dist, node = heapq.heappop(min_heap)
            if node in shortest:
                continue
            shortest[node] = dist

            for nxt, weight in graph[node]:
                if nxt not in shortest:
                    heapq.heappush(min_heap, (dist + weight, nxt))

        if len(shortest) < n:
            return -1

        return max(shortest.values())