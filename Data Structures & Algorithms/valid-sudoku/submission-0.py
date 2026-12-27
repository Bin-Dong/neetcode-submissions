class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_size = len(board)
        column_size = len(board[0])

        # check duplicates within row
        for row in range(0, row_size):
            duplicate_within_row = set()
            for column in range(0, column_size):
                element = board[row][column]
                if element in duplicate_within_row:
                    return False
                elif element == ".":
                    continue
                else:
                    duplicate_within_row.add(element)
        
        # check duplicates within column:
        for column in range (0, column_size):
            duplicate_within_column = set()
            for row in range (0, row_size):
                element = board[row][column]
                if element in duplicate_within_column:
                    return False
                elif element == ".":
                    continue
                else:
                    duplicate_within_column.add(element)
        
        # At this point, check within 3x3. Break the board up by 3x3.
        # Creates a 3x4 grid filled with 0s
        smaller_board = [[[[None, None, None] for _ in range(3)] for _ in range(3)] for _ in range(3)]
        for row in range(0, row_size):
            for column in range(0, column_size):
                row_index = row // 3
                column_index = column // 3
                within_row = row % 3
                within_column = column % 3

                smaller_board[row_index][column_index][within_row][within_column] = board[row][column]

        for row in range(0, 3):
            for column in range(0, 3):
                sb = smaller_board[row][column]
                duplicates = set()
                for i in range(0, len(sb)):
                    for j in range(0, len(sb)):
                        if sb[i][j] == ".":
                            continue
                        elif sb[i][j] in duplicates:
                            return False
                        else:
                            duplicates.add(sb[i][j])
        
        return True



        




                

                

        