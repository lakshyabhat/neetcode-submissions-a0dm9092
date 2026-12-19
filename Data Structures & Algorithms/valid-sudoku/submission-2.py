class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in range(len(board[0])):
            visit = set()
            for col in range(len(board)):
                if board[row][col] !='.' and board[row][col] in visit:
                    return False
                visit.add(board[row][col])
        
        for row in range(len(board[0])):
            visit = set()
            for col in range(len(board)):
                if board[col][row] !='.' and board[col][row] in visit:
                    return False
                visit.add(board[col][row])
        
        for row in range(0,len(board[0]),3):
            for col in range(0,len(board),3):
                visit = set()
                for j in range(row,row+3):
                    for k in range(col,col+3):
                        if board[j][k] !='.' and board[j][k] in visit:
                            return False
                        visit.add(board[j][k])
        
        return True


