# Write your solution here
letters = {1: 'A', 2: 'B', 3: 'C', 4: 'D', 5: 'E', 6: 'F',
    7: 'G', 8: 'H', 9: 'I', 10: 'J', 11: 'K', 12: 'L',
    13: 'M', 14: 'N', 15: 'O', 16: 'P', 17: 'Q', 18: 'R',
    19: 'S', 20: 'T', 21: 'U', 22: 'V', 23: 'W', 24: 'X',
    25: 'Y', 26: 'Z'}

n = int(input("Layers: "))
side = 2*n-1 # length of each row of the square
left = 1     # index of fixed letter on the left side of the row
right = 1    # index of fixed letter on the right side of the row
repeat = n-1 # index of the letter to be repeated on each row
border = 2   # "border" of the square, number of "fixed" letters on each row,
             # with "fixed" letter meaning letters to each side of the letter being repeated
             # for example:
             # when n = 4, the second row of the square is
             # DCCCCCD, with D on each side being "fixed" letters,
             # the third row of the square is
             # DCBBBCD, with DC and CD being "fixed" letters

for i in range(side, 0, -1):
    # first and last rows are filled with (side of the square) times the nth letter of the alphabet
    if i == 1 or i == side:
        print(f"{letters[n]}"*side)
    else:
        for j in range(n, n-left, -1):
            # prints the "fixed" letters on the start of the row
            print(f"{letters[j]}", end="")
        # prints the letter to be repeated
        print(f"{letters[repeat]}" * (side-border), end="")        
        right = j
        while right <= n:
            #prints the "fixed" letters on the end of the row
            print(f"{letters[right]}", end="")
            right += 1
        print()
        
        if i > n:
            border += 2
            left += 1
            repeat -= 1
        else:
            border -= 2
            left -= 1
            repeat += 1