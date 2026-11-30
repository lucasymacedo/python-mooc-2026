# Write your solution here
def everything_reversed(my_list:list[str]):
    new_list = []
    aux_list = []
    for i in range(len(my_list), 0, -1):
        new_list.append(my_list[i-1])
    for string in new_list:
        aux_list.append(string[::-1])
    return aux_list
if __name__ == "__main__":
    my_list = ["Hi", "there", "example", "one more"]
    new_list = everything_reversed(my_list)
    print(new_list)