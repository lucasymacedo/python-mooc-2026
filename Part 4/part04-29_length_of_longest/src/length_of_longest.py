# Write your solution here
def length_of_longest(my_list : list):
    new_list = []
    for item in my_list:
        new_list.append(len(item))
    return max(new_list)

if __name__ == "__main__":
    my_list = ["first", "second", "fourth", "eleventh"]
    result = length_of_longest(my_list)
    print(result)