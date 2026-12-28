# Write your solution here
def dict_of_numbers():
    numbers = {}
    first = ""
    second = ""
    for i in range(100):
        if i%10 == 0:
            if i//10 == 0:
                second = "zero"
        elif i%10 == 1:
            second = "one"
        elif i%10 == 2:
            second = "two"
        elif i%10 == 3:
            second = "three"
        elif i%10 == 4:
            second = "four"
        elif i%10 == 5:
            second = "five"
        elif i%10 == 6:
            second = "six"
        elif i%10 == 7:
            second = "seven"
        elif i%10 == 8:
            second = "eight"
        else:
            second = "nine"

        if i//10 == 1:
            first = ""
            if i%10 == 0:
                second = "ten"
            if i%10 == 1:
                second = "eleven"
            elif i%10 == 2:
                second = "twelve"
            elif i%10 == 3:
                second = "thirteen"
            elif i%10 == 4:
                second = "fourteen"
            elif i%10 == 5:
                second = "fifteen"
            elif i%10 == 6:
                second = "sixteen"
            elif i%10 == 7:
                second = "seventeen"
            elif i%10 == 8:
                second = "eighteen"
            elif i%10 == 9:
                second = "nineteen"
        elif i // 10 == 2:
            first = "twenty"
        elif i // 10 == 3:
            first = "thirty"
        elif i // 10 == 4:
            first = "forty"
        elif i // 10 == 5:
            first = "fifty"
        elif i // 10 == 6:
            first = "sixty"
        elif i // 10 == 7:
            first = "seventy"
        elif i // 10 == 8:
            first = "eighty"
        elif i // 10 == 9:
            first = "ninety"            
        if i%10 == 0 and i != 0 and i != 10:
            second = ""   
        if first == "":
            numbers[i] = second
        elif second == "":
            numbers[i] = first
        else:
            numbers[i] = first + "-" + second
    return numbers

if __name__ == "__main__":
    numbers = dict_of_numbers()
    print(numbers[2])
    print(numbers[11])
    print(numbers[45])
    print(numbers[99])
    print(numbers[0])
    print(numbers[10])
