class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        visited = set()
        queue = collections.deque([[0, 0]])

        def bfs():
            while queue:
                amt, lvl = queue.popleft()    
                if amt == amount: 
                    return lvl
                for coin in coins: 
                    if amt + coin not in visited and amt + coin <= amount: 
                        queue.append([amt + coin, lvl + 1])
                        visited.add(amt + coin)
            return -1
        return bfs()