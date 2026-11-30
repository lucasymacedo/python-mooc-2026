# Write your solution here
def shortest(my_list : list[str]):
    new_list = []
    index = 0
    my_list.sort()
    for item in my_list:
        new_list.append(len(item))
    for i in range(len(my_list)):
        if min(new_list) == len(my_list[i]):
            index = i
    return my_list[index]

if __name__ == "__main__":
    my_list = ["first", "second", "fourth", "eleventh"]
    result = shortest(my_list)
    print(result)