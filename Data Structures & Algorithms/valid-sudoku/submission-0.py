class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        dupeCol = [set() for _ in range(9)]
        dupeBox = [set() for _ in range(9)]

        for r in range(len(board)):
            dupeRow = [set() for _ in range(9)]
            for c in range(len(board)):
                cur = board[r][c]
                boxIndex =  (c // 3) + (r // 3) * 3 
                if cur == '.':
                    continue 
                elif(cur in dupeRow[r] or cur in dupeCol[c] or cur in dupeBox[boxIndex]):
                    return False
                else:
                    dupeRow[r].add(cur)
                    dupeCol[c].add(cur)
                    dupeBox[boxIndex].add(cur)

        return True



# account for rows

# account for cols

# account for boxes