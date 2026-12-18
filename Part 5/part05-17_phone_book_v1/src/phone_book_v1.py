# Write your solution here
book = {}
while(True):
    option = int(input("command (1 search, 2 add, 3 quit): 2"))
    if option == 1:
        name = input("name: ")
        if name not in book:
            print("no number")
        else:
            print(book[name])
    elif option == 2:
        name = input("name: ")
        number = input("number: ")
        book[name] = number
        print("ok!")
    elif option == 3:
        print("quitting...")
        break