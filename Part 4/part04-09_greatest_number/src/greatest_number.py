# Write your solution here
def greatest_number(n1, n2, n3):
    greatest = n1
    if(n2 > greatest):
        greatest = n2
    if(n3 > greatest):
        greatest = n3
    return greatest

# You can test your function by calling it within the following block
if __name__ == "__main__":
    greatest = greatest_number(5, 4, 8)
    print(greatest)