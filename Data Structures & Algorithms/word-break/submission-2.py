class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        poop = defaultdict(set)
        visited = set()
        for word in wordDict: 
            poop[len(word)].add(word)
        
        def dfs(s):
            if s == "":
                return True
            if s in visited:
                return False
            for i in poop:
                if s[:i] in poop[i]:
                    if dfs(s[i:]) == True:
                        return True
                visited.add(s)
            return False
        return dfs(s)