# Write your solution here
def longest_series_of_neighbours(integers : list[int]):
    new_list = []
    for i in range(len(integers) - 1):
        if abs(integers[i] - integers[i+1]) == 1:
            new_list.append(integers[i])
    return len(new_list)

if __name__ == "__main__":
    my_list = [1, 2, 5, 7, 6, 5, 6, 3, 4, 1, 0]
    print(longest_series_of_neighbours(my_list))