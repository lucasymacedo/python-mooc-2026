# Write your solution here

def anagrams(str_1:str, str_2:str):
    if sorted(str_1) == sorted(str_2):
        return True
    return False


if __name__ == "__main__":
    anagrams("tame","team")
