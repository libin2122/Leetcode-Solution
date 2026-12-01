class Solution:
    def numRabbits(self, answers: List[int]) -> int:

        s = {}
        sm = 0
        for i in answers:
            if i not in s:
                s[i] = 1
            else:
                s[i] += 1


        for i, j in s.items():
            x = i +1
            xx = math.ceil(j / x)
            sm += x * xx
        
        return sm
        