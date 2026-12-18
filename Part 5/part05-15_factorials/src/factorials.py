# Write your solution here
def factorials(n: int):
    numbers = {}    
    for i in range(1, n+1, 1):
        factorial = 1
        for j in range(1, i+1, 1):
            factorial *= j
        numbers[i] = factorial
    return numbers
if __name__ == "__main__":
    k = factorials(5)
    print(k[1])
    print(k[3])
    print(k[5])
