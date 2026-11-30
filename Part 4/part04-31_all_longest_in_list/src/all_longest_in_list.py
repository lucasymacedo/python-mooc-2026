# Write your solution here

def all_the_longest(strings:list[str]):
    new_list = []
    lengths = []
    max_length = 0
    for string in strings:
        lengths.append(len(string))
    for i in range(len(lengths)):
        if max(lengths) == lengths[i]:
            new_list.append(strings[i])
    return new_list

if __name__ == "__main__":
    my_list = ["first", "second", "fourth", "eleventh"]
    result = all_the_longest(my_list)
    print(result) # ['eleventh']