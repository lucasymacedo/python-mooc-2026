# Write your solution here
def transpose(matrix: list):
    copy = []
    for i in range(len(matrix)):
        temp = []
        for j in range(len(matrix[i])): 
            temp.append(matrix[j][i])
        copy.append(temp)
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            matrix[i][j] = copy[i][j]
    

if __name__ == "__main__":
    matrix = [[1,2,3], [4,5,6], [7,8,9]]
    transpose(matrix)
    print(matrix)
