# Write your solution here
def same_chars(str, index1, index2):
    if(len(str) <= index1 or len(str) <= index2):
        return False
    if(str[index1] == str[index2]):
        return True
    return False
    

# You can test your function by calling it within the following block
if __name__ == "__main__":
    print(same_chars("coder", 1, 2))