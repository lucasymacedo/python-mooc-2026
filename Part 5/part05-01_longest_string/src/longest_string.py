# Write your solution here
def longest(strings: list):
    lengths = []
    for string in strings:
        lengths.append(len(string))
    for i in range(len(lengths)):
        if len(strings[i]) == max(lengths):
            return strings[i]

if __name__ == "__main__":
    strings = ["hi", "hiya", "hello", "howdydoody", "hi there"]
    print(longest(strings))