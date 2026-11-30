# Write your solution here
def sum_of_positives(numbers : list):
    total = 0
    for i in range(len(numbers)):
        if numbers[i] > 0:
            total += numbers[i]
    return total

if __name__ == "__main__":
    print("The result is", sum_of_positives([0, -1, 20, -19, 5]))
