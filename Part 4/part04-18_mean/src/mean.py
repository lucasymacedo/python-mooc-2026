# Write your solution here
def mean(numbers : list):
    total = 0
    for number in numbers:
        total += number
    return(total/len(numbers))
# You can test your function by calling it within the following block
if __name__ == "__main__":
    my_list = [3, 6, -4]
    result = mean(my_list)
    print(result)