# Write your solution here

def even_numbers(integers:list):
    numbers = []
    for integer in integers:
        if(integer % 2 == 0):
            numbers.append(integer)
    return numbers


if __name__ == "__main__":
    integers = [1, 2, 3, 4, 5, 6]
    print(f"original {integers}")
    print(f"new {even_numbers(integers)}")