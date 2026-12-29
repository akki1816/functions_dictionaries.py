
def analyse_sentence(sentence):
    words = sentence.lower().split()
    frequency = {}

    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    longest = max(words, key=len) if words else ""

    return len(words), longest, frequency


sentence = input("Enter a sentence: ")

count, longest, frequency = analyse_sentence(sentence)

print("Number of words:", count)
print("Longest word:", longest)
print("Word frequency:", frequency)
