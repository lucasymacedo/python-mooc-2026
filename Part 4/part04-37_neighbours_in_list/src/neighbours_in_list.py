# Write your solution here
def longest_series_of_neighbours(integers : list[int]):
    current_len = 1
    longest_len = 1
    for i in range(len(integers) - 1):
        if abs(integers[i] - integers[i+1]) == 1:
            current_len += 1
        else:
            current_len = 1
        if current_len > longest_len:
            longest_len = current_len
    return longest_len
    

if __name__ == "__main__":
    my_list = [1, 2, 5, 7, 6, 5, 6, 3, 4, 1, 0]
    print(longest_series_of_neighbours(my_list))