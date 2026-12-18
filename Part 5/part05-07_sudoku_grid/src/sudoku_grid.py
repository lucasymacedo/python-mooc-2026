# Write your solution here
def row_correct(sudoku: list, row_no: int):
    correct = False
    squares = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    for square in sudoku[row_no]:
        if square != 0 and square in squares:
            squares.remove(square)
        elif square != 0 and square not in squares:
            return False   
    return True

def column_correct(sudoku: list, column_no: int):
    grid = []
    for row in sudoku:
        if row[column_no] != 0 and row[column_no] not in grid:
            grid.append(row[column_no])
        elif row[column_no] in grid:
            return False
    return True

def block_correct(sudoku: list, row_no: int, column_no: int):
    squares = []
    for i in range(row_no, row_no + 3, 1):
        for j in range(column_no, column_no + 3, 1):
            if sudoku[i][j] != 0 and sudoku[i][j] not in squares:
                squares.append(sudoku[i][j])
            elif sudoku[i][j] != 0 and sudoku[i][j] in squares:
                return False
    return True

def sudoku_grid_correct(sudoku: list):
    r_correct = True
    c_correct = True
    b_correct = True

    for i in range(len(sudoku)):
        if not row_correct(sudoku, i):
            r_correct = False
    for i in range(len(sudoku)):
        if not column_correct(sudoku, i):
            c_correct = False
    for i in range(0, 7, 3):
        for j in range(0, 7, 3):
            if not block_correct(sudoku, i, j):
                b_correct = False
    if r_correct and c_correct and b_correct:
        return True
    return False

#(0, 0), (0, 3), (0, 6), (3, 0), (3, 3), (3, 6), (6, 0), (6, 3) and (6, 6).

if __name__ == "__main__":
    sudoku1 = [
    [9, 0, 0, 0, 8, 0, 3, 0, 0],
    [2, 0, 0, 2, 5, 0, 7, 0, 0],
    [0, 2, 0, 3, 0, 0, 0, 0, 4],
    [2, 9, 4, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 7, 3, 0, 5, 6, 0],
    [7, 0, 5, 0, 6, 0, 4, 0, 0],
    [0, 0, 7, 8, 0, 3, 9, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 0, 3],
    [3, 0, 0, 0, 0, 0, 0, 0, 2]
    ]
    sudoku2 = [
    [2, 6, 7, 8, 3, 9, 5, 0, 4],
    [9, 0, 3, 5, 1, 0, 6, 0, 0],
    [0, 5, 1, 6, 0, 0, 8, 3, 9],
    [5, 1, 9, 0, 4, 6, 3, 2, 8],
    [8, 0, 2, 1, 0, 5, 7, 0, 6],
    [6, 7, 4, 3, 2, 0, 0, 0, 5],
    [0, 0, 0, 4, 5, 7, 2, 6, 3],
    [3, 2, 0, 0, 8, 0, 0, 5, 7],
    [7, 4, 5, 0, 0, 3, 9, 0, 1]
    ]
    sudoku = [
    [ 2, 9, 5, 0, 8, 4, 7, 1, 3 ],
    [ 6, 4, 8, 1, 3, 7, 9, 2, 5 ],
    [ 1, 7, 3, 2, 0, 9, 4, 6, 8 ],
    [ 8, 6, 0, 3, 4, 1, 2, 5, 7 ],
    [ 5, 2, 7, 8, 9, 6, 0, 3, 4 ],
    [ 3, 1, 4, 0, 7, 2, 6, 8, 9 ],
    [ 7, 5, 0, 9, 2, 8, 1, 4, 0 ],
    [ 4, 3, 6, 7, 1, 5, 8, 0, 2 ],
    [ 0, 8, 0, 4, 6, 3, 5, 7, 1 ],
    ]
    print(sudoku_grid_correct(sudoku))
    print(sudoku_grid_correct(sudoku1))
    print(sudoku_grid_correct(sudoku2))