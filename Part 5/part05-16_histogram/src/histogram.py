# Write your solution here
def histogram(word:str):
    letters = {}
    for char in word:
        if char not in letters:
            letters[char] = 1
        else:
            letters[char] += 1
    for letter in letters:
        print(letter +" " + letters[letter]* "*")
if __name__ == "__main__":
    histogram("statistically")