class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        word_set = set(wordDict)
        memo = {}
        
        def backtrack(sub: str) -> list[str]:
            if sub in memo:
                return memo[sub]
            if not sub:
                return [""]
            
            res = []
            for i in range(1, len(sub) + 1):
                prefix = sub[:i]
                if prefix in word_set:
                    for next_sentence in backtrack(sub[i:]):
                        if next_sentence:
                            res.append(prefix + " " + next_sentence)
                        else:
                            res.append(prefix)
                            
            memo[sub] = res
            return res
            
        return backtrack(s)