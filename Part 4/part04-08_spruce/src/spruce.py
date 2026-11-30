# Write your solution here
def spruce(x):
    i = 1
    aux = 1
    print("a spruce!")
    while(aux <= x):
        print(" "*(x-aux)+"*"*i)
        i+=2
        aux += 1
    print(" "*(x-1) + "*")
# You can test your function by calling it within the following block
if __name__ == "__main__":
    spruce(5)