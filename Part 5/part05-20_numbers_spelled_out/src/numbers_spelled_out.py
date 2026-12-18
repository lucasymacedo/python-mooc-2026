# Write your solution here
# def dict_of_numbers():
#     numbers = {}
#     first = ""
#     second = ""
#     for i in range(100):
#         if i%10 == 0:
#             if i//10 == 0:
#                 second = "zero"
#         elif i%10 == 1:
#             second = "one"
#         elif i%10 == 2:
#             second = "two"
#         elif i%10 == 3:
#             second = "three"
#         elif i%10 == 4:
#             second = "four"
#         elif i%10 == 5:
#             second = "five"
#         elif i%10 == 6:
#             second = "six"
#         elif i%10 == 7:
#             second = "seven"
#         elif i%10 == 8:
#             second = "eight"
#         else:
#             second = "nine"

#         if i//10 == 1:
#             first = ""
#             if i%10 == 0:
#                 second = "ten"
#             if i%10 == 1:
#                 second = "eleven"
#             elif i%10 == 2:
#                 second = "twelve"
#             elif i%10 == 3:
#                 second = "thirteen"
#             elif i%10 == 4:
#                 second = "fourteen"
#             elif i%10 == 5:
#                 second = "fifteen"
#             elif i%10 == 6:
#                 second = "sixteen"
#             elif i%10 == 7:
#                 second = "seventeen"
#             elif i%10 == 8:
#                 second = "eighteen"
#             elif i%10 == 9:
#                 second = "nineteen"
#         elif i // 10 == 2:
#             first = "twenty"
#         elif i // 10 == 3:
#             first = "thirty"
#         elif i // 10 == 4:
#             first = "forty"
#         elif i // 10 == 5:
#             first = "fifty"
#         elif i // 10 == 6:
#             first = "sixty"
#         elif i // 10 == 7:
#             first = "seventy"
#         elif i // 10 == 8:
#             first = "eighty"
#         elif i // 10 == 9:
#             first = "ninety"            
#         if i%10 == 0 and i != 0 and i != 10:
#             second = ""   
#         if first == "":
#             numbers[i] = second
#         elif second == "":
#             numbers[i] = first
#         else:
#             numbers[i] = first + "-" + second
#     return numbers
def dict_of_numbers():
    # Helper dictionaries
    singles = {0:"zero", 1:"one", 2:"two", 3:"three", 4:"four", 5:"five", 6:"six", 7:"seven", 8:"eight", 9:"nine"}
    whole_tens = {2: "twenty", 3: "thirty", 4: "forty", 5: "fifty", 6: "sixty", 7: "seventy", 8: "eighty", 9: "ninety"}
 
    numbers = {}
 
    # 0 - 9
    for i in range(10):
        numbers[i] = singles[i]
 
    # 10 - 19 are special cases
    numbers[10] = "ten"
    numbers[11] = "eleven"
    numbers[12] = "twelve"
    numbers[13] = "thirteen"
    numbers[14] = "fourteen"
    numbers[15] = "fifteen"
    numbers[16] = "sixteen"
    numbers[17] = "seventeen"
    numbers[18] = "eighteen"
    numbers[19] = "nineteen"
 
    # 20 - 99
    for i in range(2, 10):
        numbers[i * 10] = whole_tens[i]
        for j in range(1, 10):
            numbers[i * 10 + j] = whole_tens[i] + "-" + singles[j]
 
    return numbers
if __name__ == "__main__":
    numbers = dict_of_numbers()
    print(numbers[2])
    print(numbers[11])
    print(numbers[45])
    print(numbers[99])
    print(numbers[0])
    print(numbers[10])