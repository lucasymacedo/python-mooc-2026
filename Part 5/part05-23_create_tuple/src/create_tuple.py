# Write your solution here
def create_tuple(x: int, y: int, z: int):
    new_list = [x, y, z]
    return (min(new_list), max(new_list), x+y+z)

if __name__ == "__main__":
    print(create_tuple(5, 3, -1))