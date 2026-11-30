# Write your solution here
def first_word(sentence):
    index = sentence.find(" ")
    return(sentence[0:index])
def second_word(sentence):
    i = 0
    while(i < 2):
        if sentence.find(" ")!= -1:
            index = sentence.find(" ")
            word = sentence[0:index]
            sentence = sentence[index+1:]
        else:
            word = sentence
        i+= 1
    return(word)
def last_word(sentence):
    while(sentence.find(" ") != -1):
        index = sentence.find(" ")
        word = sentence[0:index]
        sentence = sentence[index+1:]
    return sentence
    # You can test your function by calling it within the following block
if __name__ == "__main__":
    sentence = "once upon a time there was a programmer"
    print(first_word(sentence))
    print(second_word(sentence))
    print(last_word(sentence))