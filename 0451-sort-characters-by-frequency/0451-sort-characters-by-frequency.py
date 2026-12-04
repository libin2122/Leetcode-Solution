from collections import Counter

class Solution:
    def frequencySort(self, s: str) -> str:
        # Step 1: Count character frequencies
        count = Counter(s)
        
        # Step 2: Create buckets where index represents the frequency
        buckets = [[] for _ in range(len(s) + 1)]
        for char, freq in count.items():
            buckets[freq].append(char)
            
        # Step 3: Build the result string from highest frequency to lowest
        res = []
        for freq in range(len(buckets) - 1, 0, -1):
            for char in buckets[freq]:
                res.append(char * freq)
                
        return "".join(res)
        