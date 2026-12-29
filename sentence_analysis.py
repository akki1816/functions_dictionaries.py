
def analyse_sentence(sentence):
    words = sentence.lower().split()

    frequency = {}

    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    if words:
        longest = max(words, key=len)
    else:
        longest = ""

    print("Number of words:", len(words))
    print("Longest word:", longest)
    print("Word frequency:", frequency)


sentence = input("Enter a sentence: ")
analyse_sentence(sentence)
