# Write your solution here

def list_sum(list_a : list, list_b : list):
    result = []
    for i in range(len(list_a)):
        result.append(list_a[i] + list_b[i])
    return result

if __name__ == "__main__":
    list_a = [1, 2, 3]
    list_b = [7, 8, 9]
    print(list_sum(a, b)) # [8, 10, 12]