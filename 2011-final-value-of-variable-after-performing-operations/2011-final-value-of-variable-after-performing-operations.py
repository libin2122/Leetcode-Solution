class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        result = 0
        for i in operations:
            if i in ["++X", "X++"]:
                result+=1
            elif i in ["--X", "X--"]:
                result-=1
        return result