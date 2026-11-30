# Write your solution here
program = []
choice = ""
i = 1
while(True):
    print(f"The list is now {program}")
    choice = input("a(d)d, (r)emove or e(x)it: ")
    if(choice == "d"):
        program.append(i)
        i += 1

    elif(choice == "r"):
        program.pop()
        i -= 1
    
    else:
        print("Bye!")
        break