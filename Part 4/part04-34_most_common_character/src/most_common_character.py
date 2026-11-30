# Write your solution here
def most_common_character(string:str):
    new_list = []
    most_common = ""
    for char in string:
        new_list.append(string.count(char))
    for i in range(len(new_list)-1, 0, -1):
        if(max(new_list) == new_list[i]):
            most_common = string[i]
    return most_common


if __name__ == "__main__":
    first_string = "abcdbde"
    print(most_common_character(first_string))

    second_string = "exemplaryelementary"
    print(most_common_character(second_string))