class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
    #board[row][column]

        for row in board: 
        #for every row on the board, we have an empty set
            seen = set()

            for num in row: #now we iterate through every num in row
                if num == ".":
                    continue
                if num in seen:
                    return False
                else:
                    seen.add(num)

        for col in range(9):
            seen = set()
            for r in range(9):
                num = board[r][col]
                if num == ".":
                    continue
                if num in seen:
                    return False
                else:
                    seen.add(num)

        boxes = {}

        for row in range(9):
            
            for col in range(9):
                num = board[row][col]
                if num == ".":
                    continue
                box = (row // 3, col // 3)
                if box not in boxes:
                    boxes[box] = set()
                
                if num in boxes[box]:
                    return False
                boxes[box].add(num)

        return True
