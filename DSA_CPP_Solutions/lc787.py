class Solution(object):
    def findCheapestPrice(self, n, flights, src, dst, k):
        """
        :type n: int
        :type flights: List[List[int]]
        :type src: int
        :type dst: int
        :type k: int
        :rtype: int
        """
        INF = float('inf')
        prices = [INF] * n
        prices[src] = 0

        # At most k stops means at most k + 1 flights
        for _ in range(k + 1):
            temp = list(prices)
            for u, v, cost in flights:
                if prices[u] != INF and prices[u] + cost < temp[v]:
                    temp[v] = prices[u] + cost
            prices = temp

        return -1 if prices[dst] == INF else prices[dst]