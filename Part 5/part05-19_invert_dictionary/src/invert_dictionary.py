# Write your solution here
def invert(dictionary: dict):
    new_dict = {}
    keys = []
    values = []
    
    for key, value in dictionary.items():
        keys.append(key)
        values.append(value)
    dictionary.clear()
    for i in range(len(keys)):
        dictionary[values[i]] = keys[i]

if __name__ == "__main__":
    s = {1: "first", 2: "second", 3: "third", 4: "fourth"}
    invert(s)
    print(s)