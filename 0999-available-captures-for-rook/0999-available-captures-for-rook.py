class Solution:
    def numRookCaptures(self, board: List[List[str]]) -> int:
        
        tar_x, tar_y = 0, 0
        for i in range(0, len(board)):
            for j in range(0, len(board[i])):
                if board[i][j] == 'R':
                    tar_x, tar_y = i, j
        count = 0
        leftie, toppie = False, False
        ch1, ch2 = True, True
        for i in range(0, 8):
            if i < tar_x:
                if board[i][tar_y] == "p":
                    toppie = True
                elif board[i][tar_y] == "B":
                    toppie = False
            elif i > tar_x :
                if board[i][tar_y] == "p" and ch1:
                    ch1 = False
                    count += 1
                elif board[i][tar_y] == "B":
                    ch1 = False
            if i < tar_y:
                if board[tar_x][i] == "p":
                    leftie = True
                elif board[tar_x][i] == "B":
                    leftie = False
            elif i > tar_y:
                if board[tar_x][i] == "p" and ch2:
                    count += 1
                    ch2 = False
                elif board[tar_x][i] == "B":
                    ch2 = False
        if leftie:
            count += 1
        if toppie:
            count += 1
        return count
        