# Write your solution here

def list_of_stars(stars : list):
    for star in stars:
        print("*"* star)


if __name__ == "__main__":
    list_of_stars([3, 7, 1, 1, 2])