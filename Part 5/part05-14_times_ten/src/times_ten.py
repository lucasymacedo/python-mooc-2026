# Write your solution here
def times_ten(start_index: int, end_index: int):
    new_dict = {}
    for i in range(start_index, end_index+1, 1):
        new_dict[i] = 10*i
    return new_dict

if __name__ == "__main__":
    d = times_ten(3, 6)
    print(d)