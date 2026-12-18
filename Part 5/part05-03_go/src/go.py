# Write your solution here
def who_won(game_board: list):
    count_0 = 0
    count_1 = 0
    count_2 = 0
    for i in range(len(game_board)):
        for j in range(len(game_board[i])):
            if game_board[i][j] == 1:
                count_1 += 1
            elif game_board[i][j] == 2:
                count_2 += 1
            else:
                count_0 += 1
    if count_1 > count_2:
        return 1
    elif count_1 < count_2:
        return 2
    return 0
if __name__ == "__main__":
    print(who_won())
