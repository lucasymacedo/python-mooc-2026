# Copy here code of line function from previous exercise and use it in your solution
def line(num, str):
    if(str != ""):
        print(str[0] * num)
    else:
        print("*" * num)

def shape(width, triangle_char, rect_height ,rect_char):
    i = 1
    while(i <= width):
        line(i, triangle_char)
        i += 1
    i = 1
    while(i<=rect_height):
        line(width, rect_char)
        i += 1
# You can test your function by calling it within the following block
if __name__ == "__main__":
    shape(5, "x", 2, "o")