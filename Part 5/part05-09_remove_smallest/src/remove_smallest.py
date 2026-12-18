# Write your solution here
def remove_smallest(numbers: list):
    aux = []
    smallest = numbers[0]
    for i in range(len(numbers)):
        if numbers[i] < smallest:
            smallest = numbers[i]
        aux.append(numbers[i])
    numbers.remove(smallest)
    # for i in range(len(aux)):
    #     if smallest == aux[i]:
    #         numbers.remove(i)
    

if __name__ == "__main__":
    numbers = [2, 4, 6, 1, 3, 5]
    remove_smallest(numbers)
    print(numbers)