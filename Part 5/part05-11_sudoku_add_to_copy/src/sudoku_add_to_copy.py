# Write your solution here
def copy_and_add(sudoku: list, row_no: int, column_no: int, number: int):
    copy = []    
    for i in range(len(sudoku)):
        temp = []
        for j in range(len(sudoku[i])):
            temp.append(sudoku[i][j])
        copy.append(temp)
    copy[row_no][column_no] = number
    return copy


def print_sudoku(sudoku: list):
    for i in range(len(sudoku)):  
        if i%3 == 0:
            print()
        for j in range(len(sudoku[i])):
            if j%3 == 0 and j != 0:
                print("", end = " ")
            if sudoku[i][j] == 0:
                print("_", end=" ")
            else:
                print(sudoku[i][j], end=" ")
        print()

def add_number(sudoku: list, row_no: int, column_no: int, number:int):
    sudoku[row_no][column_no] = number 

if __name__ == "__main__":
    sudoku  = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0]
    ]

    grid_copy = copy_and_add(sudoku, 0, 0, 2)
    print("Original:")
    print_sudoku(sudoku)
    print()
    print("Copy:")
    print_sudoku(grid_copy)