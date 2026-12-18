# Write your solution here
letters = {1: 'A', 2: 'B', 3: 'C', 4: 'D', 5: 'E', 6: 'F',
    7: 'G', 8: 'H', 9: 'I', 10: 'J', 11: 'K', 12: 'L',
    13: 'M', 14: 'N', 15: 'O', 16: 'P', 17: 'Q', 18: 'R',
    19: 'S', 20: 'T', 21: 'U', 22: 'V', 23: 'W', 24: 'X',
    25: 'Y', 26: 'Z'}

layers = int(input("Layers: "))
#layers = 4
side = 2*layers - 1
loop = 1
aux = 1
ctrl = layers-1
margin = 2
for i in range(side, 0, -1):
    if i == 1 or i == side:
        print(f"{letters[layers]}"*side)
    else:
        for j in range(layers, layers-loop, -1):
            print(f"{letters[j]}", end="")
        print(f"{letters[ctrl]}" * (side-margin), end="")
        
        aux = j
        while aux <= layers:
            print(f"{letters[aux]}", end="")
            aux += 1
        print()
        
        if i > layers:
            margin += 2
            loop += 1
            ctrl -= 1
        else:
            margin -= 2
            loop -= 1
            ctrl += 1
            
    
        
